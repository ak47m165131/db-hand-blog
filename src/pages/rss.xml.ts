import rss from '@astrojs/rss';
import type { APIRoute } from 'astro';
import { routes, SITE } from '../data/site';
import { getPosts, postSlug } from '../lib/posts';

export const GET: APIRoute = async (context) => {
  const posts = await getPosts('zh');

  return rss({
    title: SITE.name,
    description: SITE.description.zh,
    site: context.site?.toString() ?? SITE.defaultUrl,
    items: posts.map((post) => ({
      title: post.data.title,
      pubDate: post.data.pubDate,
      description: post.data.description,
      link: routes.post('zh', postSlug(post)),
      categories: [post.data.category, ...post.data.tags],
    })),
    customData: '<language>zh-CN</language>',
  });
};
