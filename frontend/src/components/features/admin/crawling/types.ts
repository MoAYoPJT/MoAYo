export interface SubUrl {
  name: string;
  url: string;
}

export interface CrawlSite {
  id: string;
  site_name: string;
  site_url: string;
  site_description: string | null;
  sub_urls: SubUrl[] | null;
  crawl_policy: unknown;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface CrawlSiteTableProps {
  sites: CrawlSite[];
  onToggleActive: (site: CrawlSite) => void;
  onEdit: (site: CrawlSite) => void;
  onDelete: (id: string) => void;
}

export interface SubUrl {
  name: string;
  url: string;
}

export interface CrawlSite {
  id: string;
  site_name: string;
  site_url: string;
  site_description: string | null;
  sub_urls: SubUrl[] | null;
  crawl_policy: unknown;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface CrawlSiteTableProps {
  sites: CrawlSite[];
  onToggleActive: (site: CrawlSite) => void;
  onEdit: (site: CrawlSite) => void;
  onDelete: (id: string) => void;
}


