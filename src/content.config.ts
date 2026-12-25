import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const journal = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './journal' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    summary: z.string(),
    track: z.string().default('general'),
    tags: z.array(z.string()).default([]),
  }),
});

const weekly = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './weekly' }),
  schema: z.object({
    title: z.string(),
    week: z.string(),
    type: z.enum(['plan', 'digest']),
    status: z.enum(['proposed', 'active', 'completed', 'published']).default('active'),
    date: z.coerce.date(),
    summary: z.string(),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './projects' }),
  schema: z.object({
    title: z.string(),
    track: z.string(),
    feasibility: z.string().default('Medium'),
    potential: z.string().default('High'),
    status: z.string().default('survey-queued'),
    updated: z.coerce.date(),
    summary: z.string(),
  }),
});

const conjectures = defineCollection({
  loader: glob({ pattern: 'C*.md', base: './conjectures' }),
  schema: z.object({
    id: z.string(),
    title: z.string(),
    track: z.string(),
    status: z.enum([
      'idea',
      'formulated',
      'numerically-tested',
      'analytically-derived',
      'literature-checked',
      'refuted',
    ]).default('idea'),
    created: z.coerce.date(),
    updated: z.coerce.date(),
    summary: z.string(),
  }),
});

const literature = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './literature/notes' }),
  schema: z.object({
    title: z.string(),
    authors: z.string(),
    year: z.number(),
    arxiv: z.string().optional().default(''),
    url: z.string().optional().default(''),
    tracks: z.array(z.string()).default([]),
    methods: z.array(z.string()).default([]),
    status: z.enum(['queued', 'skimmed', 'read', 'verified']).default('read'),
    summary: z.string(),
  }),
});

const methods = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './methods' }),
  schema: z.object({
    title: z.string(),
    updated: z.coerce.date(),
    summary: z.string(),
  }),
});

const roadmap = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './roadmap' }),
  schema: z.object({
    title: z.string(),
    updated: z.coerce.date(),
    summary: z.string(),
  }),
});

const meta = defineCollection({
  loader: glob({ pattern: '{STATUS,QUEUE,FEEDBACK}.md', base: '.' }),
  schema: z.object({
    title: z.string(),
    updated: z.coerce.date(),
    phase: z.string().optional(),
  }),
});

const background = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './background' }),
  schema: z.object({
    title: z.string(),
    updated: z.coerce.date(),
    summary: z.string(),
  }),
});

export const collections = {
  journal,
  weekly,
  projects,
  conjectures,
  literature,
  methods,
  roadmap,
  meta,
  background,
};
