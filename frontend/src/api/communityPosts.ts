import { getRequest } from './requests';

export interface CommunityPostAttachment {
  id: number;
  file_url: string;
  filename: string;
  file_type: string;
  content_type: string;
  file_size: number;
  created_at: string;
}

export interface CommunityPostItem {
  id: number;
  topic_id: number;
  user_id: number;
  title: string;
  content: string;
  attachments: CommunityPostAttachment[];
  created_at: string;
  likes_count: number;
  comments_count: number;
  views_count: number;
  is_notice: boolean;
  is_edited: boolean;
  is_liked: boolean;
  username: string;
  profile_image_url: string | null;
  experience_level: number;
  reliability_score: number;
  topic_name: string;
  announcement_id: number | null;
  announcement_title: string | null;
  announcement_content: string | null;
}

export interface CommunityPostsMeta {
  page: number;
  page_size: number;
  total: number;
}

export interface CommunityPostsResponse {
  posts: CommunityPostItem[];
  meta: CommunityPostsMeta;
}

export interface GetCommunityPostsParams {
  page?: number;
  page_size?: number;
  topic_id?: number | string | Array<number | string> | null;
}

export const getCommunityPosts = async ({
  page = 1,
  page_size = 10,
  topic_id,
}: GetCommunityPostsParams): Promise<CommunityPostsResponse> => {
  const params = new URLSearchParams();
  params.append('page', String(page));
  params.append('page_size', String(page_size));
  if (Array.isArray(topic_id)) {
    topic_id
      .filter((id) => id !== undefined && id !== null)
      .forEach((id) => params.append('topic_id', String(id)));
  } else if (topic_id !== undefined && topic_id !== null) {
    params.append('topic_id', String(topic_id));
  }

  return await getRequest<CommunityPostsResponse>(
    `/community/posts?${params.toString()}`
  );
};
