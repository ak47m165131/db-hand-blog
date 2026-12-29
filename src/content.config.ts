import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { CATEGORY_ORDER } from './data/site';

const posts = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/posts' }),
  schema: z.object({
    title: z.string().min(1),
    description: z.string().min(1),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    lang: z.enum(['zh', 'en']),
    category: z.enum(CATEGORY_ORDER),
    issue: z.string().regex(/^\d{2}$/),
    coverTheme: z.enum(['coral', 'ochre', 'sage', 'indigo']).default('coral'),
    tags: z.array(z.string()).default([]),
  }),
});

export const collections = { posts };
