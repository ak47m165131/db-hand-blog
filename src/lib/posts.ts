import { getCollection, type CollectionEntry } from 'astro:content';
import type { Lang } from '../data/site';

export type Post = CollectionEntry<'posts'>;

/** URL slug for a post. Collection IDs include the language folder, e.g. "zh/write-it-down". */
export function postSlug(post: Post): string {
  const id = post.id.replaceAll('\\', '/').replace(/\.md$/, '');
  return id.split('/').pop() ?? id;
}

/** Posts for one language, newest first. */
export async function getPosts(lang: Lang): Promise<Post[]> {
  const posts = await getCollection('posts', ({ data }) => data.lang === lang);

  return posts.sort(
    (a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf() || a.data.issue.localeCompare(b.data.issue),
  );
}

const CJK_PATTERN = /[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]/g;

/** A small, dependency-free reading-time estimate that works for mixed Chinese / English prose. */
export function readingMinutes(post: Post): number {
  const markdown = post.body ?? '';
  const text = markdown
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`[^`]*`/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[#>*_~[\]()!-]/g, ' ');

  const cjkCount = (text.match(CJK_PATTERN) ?? []).length;
  const latinWords = (text.replace(CJK_PATTERN, ' ').match(/[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*/g) ?? []).length;
  const minutes = cjkCount / 300 + latinWords / 200;

  return Math.max(1, Math.ceil(minutes));
}

export function formatDate(date: Date, lang: Lang): string {
  return new Intl.DateTimeFormat(lang === 'zh' ? 'zh-CN' : 'en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    timeZone: 'UTC',
  }).format(date);
}
