// Community API
import { getRequest, postRequest } from './requests';

// 게시글 상세 응답 타입
export type PostDetailResponse = {
  id: number;
  topic_id: number;
  user_id: number;
  title: string;
  content: string;
  image_url: string;
  created_at: string;
  likes_count: number;
  comments_count: number;
  views_count: number;
  is_notice: boolean;
  is_edited: boolean;
  username: string;
  profile_image_url: string;
  topic_name: string;
  announcement_id: number;
  announcement_title: string;
  announcement_content: string;
};

// 게시글 생성 요청 타입
export type PostCreateRequest = {
  topic_id: number;
  title: string;
  content: string;
  image_url?: string;
  announcement_id?: number;
};

// 게시글 생성 응답 타입 (PostDetailResponse와 동일)
export type PostCreateResponse = PostDetailResponse;

/**
 * 게시글 상세 조회
 *
 * @param postId - 조회할 게시글 ID
 * @returns Promise<PostDetailResponse> - 게시글 상세 정보
 */
export const getPostDetail = async (
  postId: number
): Promise<PostDetailResponse> => {
  return getRequest<PostDetailResponse>(`/community/posts/${postId}`);
};

/**
 * 게시글 생성
 *
 * @param postData - 게시글 생성 데이터
 * @returns Promise<PostCreateResponse> - 생성된 게시글 정보
 */
export const createPost = async (
  postData: PostCreateRequest
): Promise<PostCreateResponse> => {
  return postRequest<PostCreateResponse, PostCreateRequest>(
    '/community/posts',
    postData
  );
};

