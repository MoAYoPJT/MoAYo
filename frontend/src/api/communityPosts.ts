import { getRequest, patchRequest } from './requests';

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
  announcement_summary: string | null;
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

export interface SearchCommunityPostsParams {
  find?: string;
  page?: number;
  page_size?: number;
  topic_id?: number | null;
  sort_by?: 'recent' | 'views' | 'likes' | 'comments';
  search_type?: 'title' | 'content' | 'title_content';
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

/**
 * 게시글 검색
 * 백엔드 API: GET /api/community/posts/search
 * @param params 검색 파라미터
 * @returns 검색된 게시글 목록과 페이지네이션 메타데이터
 */
export const searchCommunityPosts = async ({
  find = '',
  page = 1,
  page_size = 10,
  topic_id,
  sort_by = 'recent',
  search_type = 'title_content',
}: SearchCommunityPostsParams): Promise<CommunityPostsResponse> => {
  const params = new URLSearchParams();
  params.append('find', find);
  params.append('page', String(page));
  params.append('page_size', String(page_size));
  params.append('sort_by', sort_by);
  params.append('search_type', search_type);
  if (topic_id !== undefined && topic_id !== null) {
    params.append('topic_id', String(topic_id));
  }

  return await getRequest<CommunityPostsResponse>(
    `/community/posts/search?${params.toString()}`
  );
};

export interface GetMyPostsParams {
  page?: number;
  page_size?: number;
}

/**
 * 현재 사용자의 게시글 목록 조회
 * 백엔드 API: GET /api/community/posts/my
 * @param params 페이지네이션 파라미터
 * @returns 사용자의 게시글 목록과 페이지네이션 메타데이터
 */
export const getMyPosts = async ({
  page = 1,
  page_size = 10,
}: GetMyPostsParams = {}): Promise<CommunityPostsResponse> => {
  const params = new URLSearchParams();
  params.append('page', String(page));
  params.append('page_size', String(page_size));

  return await getRequest<CommunityPostsResponse>(
    `/community/posts/my?${params.toString()}`
  );
};

export interface UpdateCommunityPostParams {
  topic_id?: number;
  title?: string;
  content?: string;
  announcement_id?: number | null;
  insert_files?: File[];
  delete_files?: number[];
}

/**
 * 게시글 수정
 * @param post_id 수정할 게시글 ID
 * @param params 수정할 게시글 정보
 * @returns 수정된 게시글 정보
 */
export const updateCommunityPost = async (
  post_id: number,
  params: UpdateCommunityPostParams
): Promise<CommunityPostItem> => {
  const formData = new FormData();

  // 선택적 필드 추가
  if (params.topic_id !== undefined) {
    formData.append('topic_id', String(params.topic_id));
  }
  if (params.title !== undefined) {
    formData.append('title', params.title);
  }
  if (params.content !== undefined) {
    formData.append('content', params.content);
  }
  if (params.announcement_id !== undefined) {
    if (params.announcement_id === null) {
      formData.append('announcement_id', '');
    } else {
      formData.append('announcement_id', String(params.announcement_id));
    }
  }

  // 파일 추가
  if (params.insert_files && params.insert_files.length > 0) {
    params.insert_files.forEach((file) => {
      formData.append('insert_files', file);
    });
  }

  // 삭제할 파일 ID 목록
  if (params.delete_files && params.delete_files.length > 0) {
    params.delete_files.forEach((fileId) => {
      formData.append('delete_files', String(fileId));
    });
  }

  return await patchRequest<CommunityPostItem>(
    `/community/posts/${post_id}`,
    formData,
    {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    }
  );
};
