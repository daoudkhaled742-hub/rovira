import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const both = z.object({ ar: z.string().default(''), en: z.string().default('') });
const bothOptional = both.default({ ar: '', en: '' });
/** Accepts only web links, so a pasted "javascript:" address can never reach a page. */
const link = z.union([z.literal(''), z.url({ protocol: /^https?$/ })]).default('');

/** The dashboard saves an empty date as "". */
const optionalDate = z.preprocess((value) => value || undefined, z.coerce.date().optional());
const textList = z.array(z.string()).default([]).transform((items) => items.filter(Boolean));

const article = z.object({
  title: z.string(),
  description: z.string(),
  date: z.coerce.date(),
  updated: optionalDate,
  takeaways: textList,
  cover: z.string().default(''),
  draft: z.boolean().default(true),
});

const md = (lang: string) =>
  defineCollection({ loader: glob({ pattern: '*.md', base: `./src/content/articles/${lang}` }), schema: article });

export const collections = {
  articlesAr: md('ar'),
  articlesEn: md('en'),
  projects: defineCollection({
    loader: glob({ pattern: '*.json', base: './src/content/projects' }),
    schema: z.object({
      title: both,
      summary: bothOptional,
      body: bothOptional,
      role: bothOptional,
      location: bothOptional,
      year: z.coerce.string().default(''),
      cover: z.string().default(''),
      images: textList,
      link,
      order: z.number().default(100),
      draft: z.boolean().default(false),
    }),
  }),
  gallery: defineCollection({
    loader: glob({ pattern: '*.json', base: './src/content/gallery' }),
    schema: z
      .object({
        title: both,
        image: z.string().default(''),
        video: link,
        date: z.coerce.date(),
      })
      .refine((item) => item.image || item.video, 'Add an image or a video link'),
  }),
};
