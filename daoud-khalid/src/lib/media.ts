import type { ImageMetadata } from 'astro';

const files = import.meta.glob<{ default: ImageMetadata }>(
  '/src/assets/media/**/*.{jpg,jpeg,png,webp,avif,JPG,JPEG,PNG,WEBP}',
  { eager: true },
);

/** Finds an uploaded image by the path the dashboard stores, e.g. "/src/assets/media/portrait.jpg". */
export function media(path: string): ImageMetadata | undefined {
  if (!path) return undefined;
  const file = files[path] ?? files[decodeURI(path)];
  if (!file) throw new Error(`Image not found: ${path}. Upload it to src/assets/media.`);
  return file.default;
}

export function youtubeId(url: string): string | undefined {
  return url.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|shorts\/|embed\/)|youtu\.be\/)([\w-]{11})/)?.[1];
}
