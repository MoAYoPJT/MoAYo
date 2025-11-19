// Community API
import { getRequest, postRequest, deleteRequest, patchRequest } from './requests';

// 게시글 첨부파일 타입
export type PostAttachment = {
  id: number;
  file_url: string;
  filename: string;
  file_type: string;
  content_type: string;
  file_size: number;
  created_at: string;
};

// 게시글 상세 응답 타입
export type PostDetailResponse = {
  id: number;
  topic_id: number;
  user_id: number;
  title: string;
  content: string;
  attachments: PostAttachment[];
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
  announcement_type: string | null;
  announcement_title: string | null;
  announcement_summary: string | null;
};

// 게시글 생성 요청 타입 (FormData용)
export type PostCreateFormData = {
  topic_id: number;
  title: string;
  content: string;
  attachments?: File[];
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
 * 게시글 생성 (FormData 방식)
 *
 * @param postData - 게시글 생성 데이터
 * @returns Promise<PostCreateResponse> - 생성된 게시글 정보
 */
export const createPost = async (
  postData: PostCreateFormData
): Promise<PostCreateResponse> => {
  const formData = new FormData();
  
  formData.append('topic_id', postData.topic_id.toString());
  formData.append('title', postData.title);
  formData.append('content', postData.content);
  
  // attachments가 있으면 각 파일을 추가
  if (postData.attachments && postData.attachments.length > 0) {
    postData.attachments.forEach((file) => {
      formData.append('attachments', file);
    });
  }
  
  // announcement_id가 있으면 추가
  if (postData.announcement_id !== undefined) {
    formData.append('announcement_id', postData.announcement_id.toString());
  }
  
  return postRequest<PostCreateResponse, FormData>(
    '/community/posts',
    formData
  );
};

/**
 * 게시글 수정 (FormData 방식)
 *
 * @param postId - 수정할 게시글 ID
 * @param postData - 게시글 수정 데이터
 * @returns Promise<PostDetailResponse> - 수정된 게시글 정보
 */
export const updatePost = async (
  postId: number,
  postData: PostCreateFormData
): Promise<PostDetailResponse> => {
  const formData = new FormData();
  
  // topic_id는 변경 시에만 보냄 (선택적)
  if (postData.topic_id !== undefined) {
    formData.append('topic_id', postData.topic_id.toString());
  }
  
  formData.append('title', postData.title);
  formData.append('content', postData.content);
  
  // attachments는 새 첨부 파일들 (기존 첨부파일을 대체)
  // 배열로 보내야 하므로 각 파일을 attachments 필드에 추가
  if (postData.attachments && postData.attachments.length > 0) {
    postData.attachments.forEach((file) => {
      formData.append('attachments', file);
    });
  }
  // attachments가 빈 배열이거나 없으면 attachments 필드를 보내지 않음
  // 백엔드에서 attachments가 없으면 기존 파일을 유지하도록 처리되어야 함
  
  // announcement_id가 있으면 추가 (None으로 설정하면 연결 해제)
  if (postData.announcement_id !== undefined) {
    formData.append('announcement_id', postData.announcement_id.toString());
  }
  
  return patchRequest<PostDetailResponse, FormData>(
    `/community/posts/${postId}`,
    formData
  );
};

// 게시글 삭제 응답 타입
export type PostDeleteResponse = {
  message: string;
};

/**
 * 게시글 삭제
 *
 * @param postId - 삭제할 게시글 ID
 * @returns Promise<PostDeleteResponse> - 삭제 결과 메시지
 */
export const deletePost = async (
  postId: number
): Promise<PostDeleteResponse> => {
  return deleteRequest<PostDeleteResponse>(`/community/posts/${postId}`);
};

// 댓글 생성 요청 타입
export type CommentCreateRequest = {
  post_id: number;
  content: string;
  parent_comment_id?: number;
};

// 댓글 응답 타입
export type CommentResponse = {
  id: number;
  post_id: number;
  user_id: number;
  content: string;
  created_at: string;
  likes_count: number;
  is_liked?: boolean;
  parent_comment_id: number | null;
  username: string;
  profile_image_url: string | null;
  replies: CommentResponse[];
};

// 댓글 목록 응답 타입
export type CommentListResponse = {
  comments: CommentResponse[];
  total: number;
};

/**
 * 댓글 생성
 *
 * @param commentData - 댓글 생성 데이터
 * @returns Promise<CommentResponse> - 생성된 댓글 정보
 */
export const createComment = async (
  commentData: CommentCreateRequest
): Promise<CommentResponse> => {
  return postRequest<CommentResponse, CommentCreateRequest>(
    '/community/comments',
    commentData
  );
};

/**
 * 게시글의 댓글 목록 조회
 *
 * @param postId - 조회할 게시글 ID
 * @returns Promise<CommentListResponse> - 댓글 목록
 */
export const getCommentsByPost = async (
  postId: number
): Promise<CommentListResponse> => {
  return getRequest<CommentListResponse>(`/community/posts/${postId}/comments`);
};

// 댓글 수정 요청 타입
export type CommentUpdateRequest = {
  content: string;
};

// 댓글 삭제 응답 타입
export type CommentDeleteResponse = {
  message: string;
};

/**
 * 댓글 수정
 *
 * @param commentId - 수정할 댓글 ID
 * @param commentData - 댓글 수정 데이터
 * @returns Promise<CommentResponse> - 수정된 댓글 정보
 */
export const updateComment = async (
  commentId: number,
  commentData: CommentUpdateRequest
): Promise<CommentResponse> => {
  return patchRequest<CommentResponse, CommentUpdateRequest>(
    `/community/comments/${commentId}`,
    commentData
  );
};

/**
 * 댓글 삭제
 *
 * @param commentId - 삭제할 댓글 ID
 * @returns Promise<CommentDeleteResponse> - 삭제 결과 메시지
 */
export const deleteComment = async (
  commentId: number
): Promise<CommentDeleteResponse> => {
  return deleteRequest<CommentDeleteResponse>(`/community/comments/${commentId}`);
};

// 게시글 좋아요 응답 타입
export type PostLikeResponse = {
  post_id: number;
  user_id: number;
  created_at: string;
};

// 게시글 좋아요 취소 응답 타입
export type SimpleMessage = {
  message: string;
};

/**
 * 게시글 좋아요
 *
 * @param postId - 좋아요할 게시글 ID
 * @returns Promise<PostLikeResponse> - 좋아요 정보
 */
export const likePost = async (
  postId: number
): Promise<PostLikeResponse> => {
  return postRequest<PostLikeResponse, never>(`/community/posts/${postId}/like`);
};

/**
 * 게시글 좋아요 취소
 *
 * @param postId - 좋아요 취소할 게시글 ID
 * @returns Promise<SimpleMessage> - 취소 결과 메시지
 */
export const unlikePost = async (
  postId: number
): Promise<SimpleMessage> => {
  return deleteRequest<SimpleMessage>(`/community/posts/${postId}/like`);
};

// 댓글 좋아요 응답 타입
export type CommentLikeResponse = {
  comment_id: number;
  user_id: number;
  created_at: string;
};

/**
 * 댓글 좋아요
 *
 * @param commentId - 좋아요할 댓글 ID
 * @returns Promise<CommentLikeResponse> - 좋아요 정보
 */
export const likeComment = async (
  commentId: number
): Promise<CommentLikeResponse> => {
  return postRequest<CommentLikeResponse, never>(
    `/community/comments/${commentId}/like`
  );
};

/**
 * 댓글 좋아요 취소
 *
 * @param commentId - 좋아요 취소할 댓글 ID
 * @returns Promise<SimpleMessage> - 취소 결과 메시지
 */
export const unlikeComment = async (
  commentId: number
): Promise<SimpleMessage> => {
  return deleteRequest<SimpleMessage>(
    `/community/comments/${commentId}/like`
  );
};

