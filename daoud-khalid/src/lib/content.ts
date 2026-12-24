import { getCollection } from 'astro:content';
import { launched, type Lang } from './site';

const isVisible = (entry: { data: { draft: boolean } }) => !launched || !entry.data.draft;

export async function getArticles(lang: Lang) {
  const entries = await getCollection(lang === 'ar' ? 'articlesAr' : 'articlesEn');
  return entries.filter(isVisible).sort((a, b) => +b.data.date - +a.data.date);
}

export async function getProjects() {
  const entries = await getCollection('projects');
  return entries.filter(isVisible).sort((a, b) => a.data.order - b.data.order);
}

export async function getGallery() {
  return (await getCollection('gallery')).sort((a, b) => +b.data.date - +a.data.date);
}
