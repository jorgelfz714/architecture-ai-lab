import os, re, shutil, sys

REPO = r"H:\Mi unidad\0000 ANTIGRAVITY\ArchitectureAI_LAB"
QUEUE_ROOT = os.path.join(REPO, ".agents", "queue")
ROADMAP = os.path.join(REPO, ".agents", "editorial-weekly-roadmap.md")
LANG_SW = os.path.join(REPO, "src", "components", "LanguageSwitcher.astro")

def find_next_week():
    for i in range(1, 20):
        wdir = os.path.join(QUEUE_ROOT, f"week-{i}")
        if os.path.isdir(wdir) and any(f.endswith(".md") for f in os.listdir(wdir)):
            return i, wdir
    return None, None

def main():
    week_num, wdir = find_next_week()
    if not wdir:
        print("NO_PENDING_WEEKS")
        return 0

    files = sorted(f for f in os.listdir(wdir) if f.endswith(".md"))
    new_pairs = []
    moved = []

    for fname in files:
        col, slug = fname.split("__", 1)
        src_path = os.path.join(wdir, fname)
        raw = open(src_path, encoding="utf-8").read()

        # Verify cover exists before publishing
        m_cov = re.search(r'^coverImage:\s*"([^"]+)"', raw, re.M)
        if m_cov:
            cov_rel = m_cov.group(1).lstrip("/")
            cov_abs = os.path.join(REPO, "public", cov_rel)
            if not os.path.exists(cov_abs):
                raise SystemExit(f"MISSING_COVER: {cov_abs} must be generated before publishing {fname}")

        m_es = re.search(r'^titleEs:\s*"([^"]+)"', raw, re.M)
        m_en = re.search(r'^titleEn:\s*"([^"]+)"', raw, re.M)
        if m_es and m_en:
            new_pairs.append((m_en.group(1), m_es.group(1)))

        # Strip queue metadata comments
        cleaned = re.sub(r'\n<!-- TARGET_COLLECTION:.*?-->', '', raw)
        cleaned = re.sub(r'\n<!-- NANO_BANANA_PROMPT:.*?-->', '', cleaned).rstrip() + "\n"

        dst_path = os.path.join(REPO, "src", "content", col, slug)
        open(dst_path, "w", encoding="utf-8").write(cleaned)
        os.remove(src_path)
        moved.append(dst_path)

    # Remove empty week folder
    if not os.listdir(wdir):
        os.rmdir(wdir)

    # Update LanguageSwitcher.astro with new ES<->EN title pairs
    if new_pairs and os.path.exists(LANG_SW):
        sw_txt = open(LANG_SW, encoding="utf-8").read()
        marker = "      // AUTO_POST_TITLES_END"
        if marker in sw_txt:
            additions = []
            for en_t, es_t in new_pairs:
                en_esc = en_t.replace("'", "\\'")
                es_esc = es_t.replace("'", "\\'")
                if f"'{en_esc}'" not in sw_txt:
                    additions.append(f"      '{en_esc}': '{es_esc}'")
            if additions:
                sw_txt = sw_txt.replace(marker, ",\n".join(additions) + "\n" + marker)
                sw_txt = re.sub(r"('Structured Design Critique Protocol[^\n]+)\n(\s*')", r"\1,\n\2", sw_txt)
                open(LANG_SW, "w", encoding="utf-8").write(sw_txt)

    # Check off week in roadmap
    if os.path.exists(ROADMAP):
        rm = open(ROADMAP, encoding="utf-8").read()
        header = f"### Semana {week_num} "
        idx = rm.find(header)
        if idx != -1:
            next_idx = rm.find("\n### Semana ", idx + 1)
            sec = rm[idx:next_idx] if next_idx != -1 else rm[idx:]
            sec_done = sec.replace("- [ ] ", "- [x] ")
            rm = rm[:idx] + sec_done + (rm[next_idx:] if next_idx != -1 else "")
            open(ROADMAP, "w", encoding="utf-8").write(rm)

    print(f"PUBLISHED_WEEK_{week_num}: {len(moved)} posts moved, {len(new_pairs)} bilingual titles synced.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
