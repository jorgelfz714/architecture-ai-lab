import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const workCollection = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/work' }),
  schema: z.object({
    title: z.string(),
    titleEs: z.string().optional(),
    titleEn: z.string().optional(),
    description: z.string(),
    category: z.literal('work').default('work'),
    lang: z.enum(['es', 'en']).default('es'),
    date: z.string(),
    tags: z.array(z.string()).default([]),
    topics: z.array(z.string()).default([]),
    status: z.enum(['draft', 'ready', 'published']).default('draft'),
    featured: z.boolean().default(false),
    downloads: z.number().int().nonnegative().default(0),
    coverImage: z.string().optional(),
  }),
});

const experimentsCollection = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/experiments' }),
  schema: z.object({
    title: z.string(),
    titleEs: z.string().optional(),
    titleEn: z.string().optional(),
    description: z.string(),
    category: z.literal('experiment').default('experiment'),
    lang: z.enum(['es', 'en']).default('es'),
    date: z.string(),
    tags: z.array(z.string()).default([]),
    topics: z.array(z.string()).default([]),
    status: z.enum(['draft', 'ready', 'published']).default('draft'),
    featured: z.boolean().default(false),
    question: z.string().optional(),
    tools: z.array(z.string()).optional(),
    idCode: z.string().optional(),
    readingTime: z.string().optional(),
    peerReviewed: z.boolean().default(true),
    doi: z.string().optional(),
    downloads: z.number().int().nonnegative().default(0),
    coverImage: z.string().optional(),
  }),
});

const notesCollection = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/notes' }),
  schema: z.object({
    title: z.string(),
    titleEs: z.string().optional(),
    titleEn: z.string().optional(),
    description: z.string(),
    category: z.literal('note').default('note'),
    lang: z.enum(['es', 'en']).default('es'),
    date: z.string(),
    tags: z.array(z.string()).default([]),
    topics: z.array(z.string()).default([]),
    status: z.enum(['draft', 'ready', 'published']).default('draft'),
    featured: z.boolean().default(false),
    downloads: z.number().int().nonnegative().default(0),
    coverImage: z.string().optional(),
  }),
});

const resourcesCollection = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/resources' }),
  schema: z.object({
    title: z.string(),
    titleEs: z.string().optional(),
    titleEn: z.string().optional(),
    description: z.string(),
    category: z.literal('resource').default('resource'),
    lang: z.enum(['es', 'en']).default('es'),
    date: z.string(),
    tags: z.array(z.string()).default([]),
    topics: z.array(z.string()).default([]),
    status: z.enum(['draft', 'ready', 'published']).default('draft'),
    featured: z.boolean().default(false),
    resourceType: z.string().optional(),
    downloads: z.number().int().nonnegative().default(0),
    coverImage: z.string().optional(),
  }),
});

export const collections = {
  work: workCollection,
  experiments: experimentsCollection,
  notes: notesCollection,
  resources: resourcesCollection,
};
