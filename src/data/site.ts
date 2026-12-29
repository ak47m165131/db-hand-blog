export type Lang = 'zh' | 'en';
export type Section = 'home' | 'blog' | 'about' | 'post' | 'none';

export const SITE = {
  name: 'DB·Hand 手记',
  brand: 'DB·Hand',
  author: 'DB·Hand',
  login: 'ak47m165131',
  github: 'https://github.com/ak47m165131',
  repoUrl: 'https://github.com/ak47m165131/db-hand-blog',
  templateUrl: 'https://github.com/webvs2/astro-art-template',
  avatar: '/images/db-hand-avatar.jpg',
  defaultUrl: 'https://db-hand-blog.vercel.app',
  location: 'Japan / Singapore',
  company: 'Freelancing',
  tagline: {
    zh: '把想法，慢慢写成自己的样子。',
    en: 'Writing my way into my own shape.',
  },
  description: {
    zh: 'DB·Hand 的个人博客：关于学习、自由职业与日常思考的双语手记。',
    en: 'The personal blog of DB·Hand: bilingual notes on learning, freelancing, and everyday thinking.',
  },
} as const;

export const CATEGORY_ORDER = ['notes', 'learning', 'work', 'building'] as const;
export type Category = (typeof CATEGORY_ORDER)[number];

export const categoryLabels: Record<Lang, Record<Category, string>> = {
  zh: {
    notes: '思考',
    learning: '学习',
    work: '工作',
    building: '构建',
  },
  en: {
    notes: 'Notes',
    learning: 'Learning',
    work: 'Work',
    building: 'Building',
  },
};

export const routes = {
  home: (lang: Lang) => (lang === 'zh' ? '/' : '/en/'),
  blog: (lang: Lang) => (lang === 'zh' ? '/blog/' : '/en/blog/'),
  about: (lang: Lang) => (lang === 'zh' ? '/about/' : '/en/about/'),
  post: (lang: Lang, slug: string) => (lang === 'zh' ? `/blog/${slug}/` : `/en/blog/${slug}/`),
  rss: (lang: Lang) => (lang === 'zh' ? '/rss.xml' : '/en/rss.xml'),
};

export function otherLang(lang: Lang): Lang {
  return lang === 'zh' ? 'en' : 'zh';
}

export function alternatePath(lang: Lang, section: Section, slug?: string): string {
  const target = otherLang(lang);

  switch (section) {
    case 'blog':
      return routes.blog(target);
    case 'about':
      return routes.about(target);
    case 'post':
      return slug ? routes.post(target, slug) : routes.blog(target);
    case 'home':
    case 'none':
    default:
      return routes.home(target);
  }
}

export const UI = {
  zh: {
    nav: {
      home: '首页',
      blog: '文章',
      about: '关于',
      github: 'GitHub',
    },
    navAria: '主导航',
    langSwitch: 'EN',
    langSwitchAria: '切换到英文',
    menuOpen: '打开导航菜单',
    menuClose: '关闭导航菜单',
    all: '全部',
    filterLabel: '按分类筛选',
    emptyCategory: '这个分类里还没有文章。',
    emptyPosts: '文章还在路上。',
    readMore: '阅读全文',
    readTime: (minutes: number) => `约 ${minutes} 分钟`,
    minRead: (minutes: number) => `${minutes} 分钟阅读`,
    tagsLabel: '文章标签',
    allPosts: '全部文章',
    prev: '上一篇',
    next: '下一篇',
    footer: {
      note: '一个自由职业者的学习与生活手记。慢慢写，慢慢改。',
      browse: '浏览',
      find: '找到我',
      home: '首页',
      blog: '文章',
      about: '关于',
      github: 'GitHub',
      rss: 'RSS 订阅',
      built: '用 Astro 构建 · 设计起点',
      top: '回到顶部',
    },
  },
  en: {
    nav: {
      home: 'Home',
      blog: 'Writing',
      about: 'About',
      github: 'GitHub',
    },
    navAria: 'Primary navigation',
    langSwitch: '中文',
    langSwitchAria: 'Switch to Chinese',
    menuOpen: 'Open navigation menu',
    menuClose: 'Close navigation menu',
    all: 'All',
    filterLabel: 'Filter by category',
    emptyCategory: 'No notes in this category yet.',
    emptyPosts: 'Notes are on their way.',
    readMore: 'Read the note',
    readTime: (minutes: number) => `${minutes} min read`,
    minRead: (minutes: number) => `${minutes} min read`,
    tagsLabel: 'Tags',
    allPosts: 'All notes',
    prev: 'Previous',
    next: 'Next',
    footer: {
      note: "A freelancer's notes on learning and everyday life. Write slowly; revise slowly.",
      browse: 'Browse',
      find: 'Find me',
      home: 'Home',
      blog: 'Writing',
      about: 'About',
      github: 'GitHub',
      rss: 'RSS feed',
      built: 'Built with Astro · Design starting point',
      top: 'Back to top',
    },
  },
} as const;
