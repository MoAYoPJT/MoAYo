import { useParams, useNavigate } from 'react-router-dom';
import { useState, useEffect } from 'react';
import {
  Box,
  Text,
  VStack,
  Container,
  type ContainerProps,
  HStack,
  Avatar,
  Input,
  Separator,
  Icon,
  Button,
} from '@chakra-ui/react';
import { FaHeart } from 'react-icons/fa';
import { LuPencil, LuTrash2 } from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import DeleteConfirmModal from '@/components/common/modal/DeleteConfirmModal';
import ImagePreview from '@/components/common/image/ImagePreview';
import ImageViewerModal from '@/components/common/image/ImageViewerModal';
import {
  PostLikeStat,
  PostCommentStat,
} from '@/components/features/community/PostReactionStat';
import AnnouncementEmbed from '@/components/features/community/AnnouncementEmbed';
import {
  getPostDetail,
  deletePost,
  createComment,
  getCommentsByPost,
  updateComment,
  deleteComment,
  likePost,
  unlikePost,
  likeComment,
  unlikeComment,
  type PostDetailResponse,
  type CommentResponse,
} from '@/api/community';
import { useAuthStore } from '@/stores/authStore';
import { toaster } from '@/components/ui/toaster';

type CommunityPostDetailPageProps = {
  containerProps?: ContainerProps;
  showBackLink?: boolean;
  backLinkLabel?: string;
  onBackClick?: () => void;
};

const CommunityPostDetailPage = ({
  containerProps,
  showBackLink = true,
  backLinkLabel = '뒤로가기',
  onBackClick,
}: CommunityPostDetailPageProps) => {
  const { postId } = useParams<{ postId: string }>();
  const navigate = useNavigate();
  const [comment, setComment] = useState('');
  const [postData, setPostData] = useState<PostDetailResponse | null>(null);
  const [comments, setComments] = useState<CommentResponse[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isDeleting, setIsDeleting] = useState(false);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState(false);
  const [isSubmittingComment, setIsSubmittingComment] = useState(false);
  const [editingCommentId, setEditingCommentId] = useState<number | null>(null);
  const [editingCommentContent, setEditingCommentContent] = useState('');
  const [deleteCommentModalOpen, setDeleteCommentModalOpen] = useState(false);
  const [commentToDelete, setCommentToDelete] = useState<number | null>(null);
  const [isDeletingComment, setIsDeletingComment] = useState(false);
  const [isImageViewerOpen, setIsImageViewerOpen] = useState(false);
  const [imageViewerIndex, setImageViewerIndex] = useState(0);
  const [commentLikeLoading, setCommentLikeLoading] = useState<number | null>(
    null
  );

  // 현재 로그인한 사용자 ID 가져오기
  const currentUserId = useAuthStore((state) => state.getUserId());
  const authUser = useAuthStore((state) => state.user);

  /**
   * 게시글 작성자와 현재 사용자 ID 비교
   * @param postUserId 게시글 작성자 ID
   * @returns 작성자와 일치하면 true
   */
  const isPostAuthor = (postUserId: number): boolean => {
    if (!currentUserId) return false;
    return currentUserId === postUserId;
  };

  /**
   * 댓글 작성자와 현재 사용자 ID 비교
   * @param commentUserId 댓글 작성자 ID
   * @returns 작성자와 일치하면 true
   */
  const isCommentAuthor = (commentUserId: number): boolean => {
    if (!currentUserId) return false;
    return currentUserId === commentUserId;
  };

  useEffect(() => {
    const fetchPostDetail = async () => {
      if (!postId) return;

      try {
        setIsLoading(true);
        const [postData, commentsData] = await Promise.all([
          getPostDetail(Number(postId)),
          getCommentsByPost(Number(postId)),
        ]);
        setPostData(postData);
        setComments(commentsData.comments);
      } catch (error) {
        console.error('게시글 상세 로드 실패:', error);
        setPostData(null);
        setComments([]);
      } finally {
        setIsLoading(false);
      }
    };

    fetchPostDetail();
  }, [postId]);

  // 날짜 포맷팅 함수
  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  // 댓글 날짜 포맷팅 함수 (상대 시간 또는 절대 시간)
  const formatCommentDate = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now.getTime() - date.getTime();
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);

    if (diffMins < 1) return '방금 전';
    if (diffMins < 60) return `${diffMins}분 전`;
    if (diffHours < 24) return `${diffHours}시간 전`;
    if (diffDays < 7) return `${diffDays}일 전`;
    return formatDate(dateString);
  };

  const baseContainerProps: ContainerProps = {
    maxW: '4xl',
    pt: 10,
    pb: 28,
    ...(containerProps ?? {}),
  };
  const contentPaddingX = containerProps?.px ?? { base: 4, md: 8 };
  const handleBackNavigation = () => {
    if (onBackClick) {
      onBackClick();
      return;
    }
    navigate('/community');
  };

  if (isLoading) {
    return (
      <Container {...baseContainerProps}>
        <Box textAlign="center" py={12}>
          <Text textStyle="body-md" color="gray.500">
            로딩 중...
          </Text>
        </Box>
      </Container>
    );
  }

  if (!postData) {
    return (
      <Container {...baseContainerProps}>
        <Box textAlign="center" py={12}>
          <Text textStyle="body-md" color="gray.500">
            게시글을 찾을 수 없습니다.
          </Text>
        </Box>
      </Container>
    );
  }

  const handleSubmitComment = async () => {
    if (!comment.trim() || !postId || isSubmittingComment) return;

    try {
      setIsSubmittingComment(true);
      const newComment = await createComment({
        post_id: Number(postId),
        content: comment.trim(),
      });

      // 댓글 목록에 새 댓글 추가
      setComments((prev) => [...prev, newComment]);

      // 게시글 상세 정보 새로고침 (댓글 수 업데이트)
      const updatedPostData = await getPostDetail(Number(postId));
      setPostData(updatedPostData);

      setComment('');
    } catch (error) {
      console.error('댓글 작성 실패:', error);
      alert('댓글 작성에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsSubmittingComment(false);
    }
  };

  const handleDeleteClick = () => {
    setIsDeleteModalOpen(true);
  };

  const handleDeleteConfirm = async () => {
    if (!postId || !postData) return;

    try {
      setIsDeleting(true);
      await deletePost(Number(postId));
      setIsDeleteModalOpen(false);
      navigate('/community');
    } catch (error) {
      console.error('게시글 삭제 실패:', error);
      alert('게시글 삭제에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsDeleting(false);
    }
  };

  const handleDeleteCancel = () => {
    setIsDeleteModalOpen(false);
  };

  const handleEditComment = (comment: CommentResponse) => {
    setEditingCommentId(comment.id);
    setEditingCommentContent(comment.content);
  };

  const handleCancelEdit = () => {
    setEditingCommentId(null);
    setEditingCommentContent('');
  };

  const handleSaveEdit = async (commentId: number) => {
    if (!editingCommentContent.trim()) return;

    try {
      const updatedComment = await updateComment(commentId, {
        content: editingCommentContent.trim(),
      });

      // 댓글 목록 업데이트
      setComments((prev) =>
        prev.map((c) => (c.id === commentId ? updatedComment : c))
      );

      setEditingCommentId(null);
      setEditingCommentContent('');
    } catch (error) {
      console.error('댓글 수정 실패:', error);
      alert('댓글 수정에 실패했습니다. 다시 시도해주세요.');
    }
  };

  const handleDeleteCommentClick = (commentId: number) => {
    setCommentToDelete(commentId);
    setDeleteCommentModalOpen(true);
  };

  const handleDeleteCommentConfirm = async () => {
    if (!commentToDelete) return;

    try {
      setIsDeletingComment(true);
      await deleteComment(commentToDelete);

      // 댓글 목록에서 제거
      setComments((prev) => prev.filter((c) => c.id !== commentToDelete));

      // 게시글 상세 정보 새로고침 (댓글 수 업데이트)
      if (postId) {
        const updatedPostData = await getPostDetail(Number(postId));
        setPostData(updatedPostData);
      }

      setDeleteCommentModalOpen(false);
      setCommentToDelete(null);
    } catch (error) {
      console.error('댓글 삭제 실패:', error);
      alert('댓글 삭제에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsDeletingComment(false);
    }
  };

  const handleDeleteCommentCancel = () => {
    setDeleteCommentModalOpen(false);
    setCommentToDelete(null);
  };

  // 댓글 좋아요 클릭 핸들러
  const handleCommentLikeClick = async (
    commentId: number,
    currentIsLiked: boolean
  ) => {
    if (commentLikeLoading === commentId || !postId) return;

    // 로그인 체크
    if (!authUser) {
      toaster.create({
        title: '로그인이 필요합니다',
        description: '좋아요 기능을 사용하려면 로그인해주세요.',
        type: 'warning',
        meta: { closable: true },
      });
      return;
    }

    try {
      setCommentLikeLoading(commentId);

      // 먼저 서버에서 최신 댓글 목록 확인
      const commentsData = await getCommentsByPost(Number(postId));
      
      // 해당 댓글 찾기 (댓글 또는 대댓글)
      const findComment = (
        comments: CommentResponse[]
      ): CommentResponse | null => {
        for (const comment of comments) {
          if (comment.id === commentId) {
            return comment;
          }
          if (comment.replies && comment.replies.length > 0) {
            const reply = comment.replies.find((r) => r.id === commentId);
            if (reply) return reply;
          }
        }
        return null;
      };

      const serverComment = findComment(commentsData.comments);
      if (!serverComment) {
        console.warn(`댓글 ${commentId}를 찾을 수 없습니다.`);
        return;
      }

      const serverIsLiked = Boolean(serverComment.is_liked);
      const serverLikesCount = serverComment.likes_count || 0;

      // 서버 상태와 클라이언트 상태가 다르면 서버 상태로 동기화
      if (serverIsLiked !== currentIsLiked) {
        // 서버 상태로 먼저 동기화
        setComments((prevComments) =>
          prevComments.map((comment) => {
            if (comment.id === commentId) {
              return {
                ...comment,
                is_liked: serverIsLiked,
                likes_count: serverLikesCount,
              };
            }
            if (comment.replies && comment.replies.length > 0) {
              return {
                ...comment,
                replies: comment.replies.map((reply) =>
                  reply.id === commentId
                    ? {
                        ...reply,
                        is_liked: serverIsLiked,
                        likes_count: serverLikesCount,
                      }
                    : reply
                ),
              };
            }
            return comment;
          })
        );
        // 서버 상태에 따라 올바른 액션 수행
        if (serverIsLiked) {
          await unlikeComment(commentId);
        } else {
          await likeComment(commentId);
        }
      } else {
        // Optimistic update: 즉시 UI 업데이트
        const newIsLiked = !currentIsLiked;
        const newLikesCount = currentIsLiked
          ? (serverLikesCount > 0 ? serverLikesCount - 1 : 0)
          : serverLikesCount + 1;

        setComments((prevComments) =>
          prevComments.map((comment) => {
            if (comment.id === commentId) {
              return {
                ...comment,
                is_liked: newIsLiked,
                likes_count: newLikesCount,
              };
            }
            if (comment.replies && comment.replies.length > 0) {
              return {
                ...comment,
                replies: comment.replies.map((reply) =>
                  reply.id === commentId
                    ? {
                        ...reply,
                        is_liked: newIsLiked,
                        likes_count: newLikesCount,
                      }
                    : reply
                ),
              };
            }
            return comment;
          })
        );

        // 상태가 일치하면 클라이언트 상태에 따라 액션 수행
        if (currentIsLiked) {
          await unlikeComment(commentId);
        } else {
          await likeComment(commentId);
        }
      }

      // 좋아요 성공 후 댓글 목록 새로고침하여 최신 상태 동기화
      const updatedCommentsData = await getCommentsByPost(Number(postId));
      setComments(updatedCommentsData.comments);
    } catch (error) {
      console.error('댓글 좋아요 처리 실패:', error);
      // 에러 발생 시 댓글 목록 새로고침하여 서버 상태로 복원
      if (postId) {
        try {
          const commentsData = await getCommentsByPost(Number(postId));
          setComments(commentsData.comments);
        } catch (refreshError) {
          console.error('댓글 목록 새로고침 실패:', refreshError);
        }
      }

      // 사용자에게 피드백 제공
      const errorMessage = '댓글 좋아요 처리에 실패했습니다. 다시 시도해주세요.';
      console.warn(errorMessage);
    } finally {
      setCommentLikeLoading(null);
    }
  };

  // 좋아요 클릭 핸들러
  const handleLikeClick = async () => {
    if (!postData || !postId) return;

    // 로그인 체크
    if (!authUser) {
      toaster.create({
        title: '로그인이 필요합니다',
        description: '좋아요 기능을 사용하려면 로그인해주세요.',
        type: 'warning',
        meta: { closable: true },
      });
      return;
    }

    const wasLiked = postData.is_liked;
    const previousLikesCount = postData.likes_count;

    // Optimistic update: 즉시 UI 업데이트
    setPostData({
      ...postData,
      is_liked: !wasLiked,
      likes_count: wasLiked ? previousLikesCount - 1 : previousLikesCount + 1,
    });

    try {
      if (wasLiked) {
        await unlikePost(Number(postId));
      } else {
        await likePost(Number(postId));
      }
      // 성공 시 최신 데이터로 업데이트
      const updatedPostData = await getPostDetail(Number(postId));
      setPostData(updatedPostData);
    } catch (error) {
      console.error('좋아요 처리 실패:', error);
      // 실패 시 이전 상태로 롤백
      setPostData({
        ...postData,
        is_liked: wasLiked,
        likes_count: previousLikesCount,
      });
      alert('좋아요 처리에 실패했습니다. 다시 시도해주세요.');
    }
  };

  return (
    <Container {...baseContainerProps}>
      <VStack align="stretch" gap={0}>
        {showBackLink ? (
          <Box px={contentPaddingX} mb={2}>
            <Button
              variant="ghost"
              color="gray.500"
              bg="transparent"
              _hover={{ bg: 'transparent', color: 'gray.700' }}
              _active={{ bg: 'transparent' }}
              _focus={{ outline: 'none', boxShadow: 'none' }}
              onClick={handleBackNavigation}
              px={0}
            >
              {backLinkLabel}
            </Button>
          </Box>
        ) : null}
        {/* 게시글 헤더 */}
        <Box px={contentPaddingX} pb={4}>
          <VStack align="stretch" gap={4}>
            {/* 제목과 수정 버튼 */}
            <HStack justify="space-between" align="flex-start">
              <Text
                textStyle="heading-lg"
                fontWeight="semibold"
                color="gray.900"
                flex={1}
              >
                {postData.title}
              </Text>
              {/* 게시글 작성자만 수정/삭제 버튼 표시 */}
              {postData && isPostAuthor(postData.user_id) && (
                <HStack gap={2}>
                  <BaseButton
                    variant="ghost"
                    colorPalette="gray"
                    onClick={() => navigate(`/community/posts/${postId}/edit`)}
                    size="xs"
                    w="auto"
                    h="28px"
                    px={1}
                  >
                    <HStack gap={1}>
                      <LuPencil size={12} />
                      <Text fontSize="xs">수정</Text>
                    </HStack>
                  </BaseButton>
                  <BaseButton
                    variant="ghost"
                    colorPalette="gray"
                    onClick={handleDeleteClick}
                    size="xs"
                    w="auto"
                    h="28px"
                    px={1}
                    disabled={isDeleting}
                  >
                    <HStack gap={1} color="red.500">
                      <LuTrash2 size={12} />
                      <Text fontSize="xs">삭제</Text>
                    </HStack>
                  </BaseButton>
                </HStack>
              )}
            </HStack>

            {/* 작성자 정보 */}
            <HStack gap={3} align="center" justify="space-between">
              <HStack gap={3} align="center">
                <Avatar.Root size="sm" bg="gray.100">
                  <Avatar.Image
                    src={postData.profile_image_url || undefined}
                    alt={postData.username}
                  />
                  <Avatar.Fallback name={postData.username} />
                </Avatar.Root>
                <Text textStyle="body-md" color="gray.700">
                  {postData.username}
                </Text>
              </HStack>
              <HStack gap={2} align="center">
                <Text textStyle="body-sm" color="gray.500">
                  조회 {postData.views_count}
                </Text>
                <Text textStyle="body-sm" color="gray.500">
                  {formatDate(postData.created_at)}
                </Text>
                {postData.is_edited && (
                  <Text textStyle="body-sm" color="gray.400">
                    수정됨
                  </Text>
                )}
              </HStack>
            </HStack>
          </VStack>
        </Box>

        <Box px={contentPaddingX}>
          <Separator />
        </Box>

        {/* 게시글 본문 */}
        <Box px={contentPaddingX} py={6} minH="200px">
          <VStack align="stretch" gap={6}>
            {/* 본문 텍스트 */}
            <Text
              textStyle="body-md"
              color="gray.800"
              whiteSpace="pre-wrap"
              lineHeight="1.8"
            >
              {postData.content}
            </Text>
          </VStack>
        </Box>

        {/* 첨부된 공지사항 */}
        {postData.announcement_id && postData.announcement_title && (
          <Box px={contentPaddingX} pb={4}>
            <AnnouncementEmbed
              announcementId={postData.announcement_id}
              announcementTitle={postData.announcement_title}
              announcementSummary={postData.announcement_summary}
              announcementType={
                (postData.announcement_type as 'NOTICE' | 'FESTIVAL') || 'NOTICE'
              }
            />
          </Box>
        )}

        {/* 이미지 미리보기 */}
        {postData.attachments &&
          postData.attachments.length > 0 &&
          (() => {
            const imageAttachments = postData.attachments.filter(
              (attachment) => attachment.file_type === 'image'
            );

            if (imageAttachments.length === 0) return null;

            return (
              <Box px={contentPaddingX}>
                <ImagePreview
                  images={imageAttachments.map((attachment) => ({
                    id: attachment.id,
                    url: attachment.file_url,
                    alt: attachment.filename,
                  }))}
                  onImageClick={(index) => {
                    setImageViewerIndex(index);
                    setIsImageViewerOpen(true);
                  }}
                />
              </Box>
            );
          })()}

        {/* 좋아요/댓글 수 */}
        <Box px={contentPaddingX} pb={2}>
          <HStack gap={6}>
            <PostLikeStat
              count={postData.likes_count}
              isActive={postData.is_liked}
              onClick={handleLikeClick}
            />
            <PostCommentStat count={postData.comments_count} />
          </HStack>
        </Box>

        {/* 댓글 입력란 */}
        <Box px={contentPaddingX} pt={2}>
          <VStack align="stretch" gap={3}>
            <HStack gap={3}>
              <Input
                placeholder="댓글을 입력해주세요."
                value={comment}
                onChange={(e) => setComment(e.target.value)}
                onKeyPress={(e) => {
                  if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    handleSubmitComment();
                  }
                }}
                flex={1}
                bg="white"
                borderColor="gray.300"
                rounded="3xl"
                _focus={{
                  borderColor: 'blue.300',
                  boxShadow: '0 0 0 1px #A4B8FB',
                }}
              />
              <BaseButton
                variant="primary"
                colorPalette="brand"
                onClick={handleSubmitComment}
                w="60px"
                h="40px"
                disabled={!comment.trim() || isSubmittingComment}
              >
                {isSubmittingComment ? '작성 중...' : '작성'}
              </BaseButton>
            </HStack>
          </VStack>
        </Box>

        {/* 댓글 목록 */}
        <Box px={contentPaddingX} py={6}>
          <VStack align="stretch" gap={0}>
            {comments.length === 0 ? (
              <Box py={8} textAlign="center">
                <Text textStyle="body-md" color="gray.500">
                  아직 댓글이 없습니다.
                </Text>
              </Box>
            ) : (
              comments.map((comment, index) => (
                <Box key={comment.id}>
                  <VStack align="stretch" gap={3} py={4}>
                    <HStack gap={3} align="flex-end" justify="space-between">
                      <HStack gap={3} align="center">
                        <Avatar.Root size="sm" bg="gray.100">
                          {comment.profile_image_url ? (
                            <Avatar.Image
                              src={comment.profile_image_url}
                              alt={comment.username}
                            />
                          ) : null}
                          <Avatar.Fallback name={comment.username} />
                        </Avatar.Root>
                        <VStack align="stretch" gap={0}>
                          <Text
                            textStyle="body-md"
                            fontWeight="600"
                            color="gray.700"
                          >
                            {comment.username}
                          </Text>
                          <Text fontSize="xs" color="gray.400" mt="-4px">
                            {formatCommentDate(comment.created_at)}
                          </Text>
                        </VStack>
                      </HStack>
                      {/* 본인 댓글인 경우 수정/삭제 버튼 표시 */}
                      {isCommentAuthor(comment.user_id) && (
                        <HStack gap={0} justify="flex-end">
                          {editingCommentId === comment.id ? (
                            <>
                              <BaseButton
                                variant="ghost"
                                colorPalette="gray"
                                size="xs"
                                w="auto"
                                h="24px"
                                px={2}
                                onClick={handleCancelEdit}
                              >
                                <Text fontSize="xs">취소</Text>
                              </BaseButton>
                              <BaseButton
                                variant="ghost"
                                colorPalette="brand"
                                size="xs"
                                w="auto"
                                h="24px"
                                px={2}
                                onClick={() => handleSaveEdit(comment.id)}
                                disabled={!editingCommentContent.trim()}
                              >
                                <Text fontSize="xs">저장</Text>
                              </BaseButton>
                            </>
                          ) : (
                            <>
                              <BaseButton
                                variant="ghost"
                                colorPalette="gray"
                                size="xs"
                                w="auto"
                                h="24px"
                                px={2}
                                onClick={() => handleEditComment(comment)}
                              >
                                <HStack gap={1}>
                                  <LuPencil size={10} />
                                  {/* <Text fontSize="xs">수정</Text> */}
                                </HStack>
                              </BaseButton>
                              <BaseButton
                                variant="ghost"
                                colorPalette="gray"
                                size="xs"
                                w="auto"
                                h="24px"
                                px={2}
                                onClick={() =>
                                  handleDeleteCommentClick(comment.id)
                                }
                              >
                                <HStack gap={1} color="red.500">
                                  <LuTrash2 size={10} />
                                  {/* <Text fontSize="xs">삭제</Text> */}
                                </HStack>
                              </BaseButton>
                            </>
                          )}
                        </HStack>
                      )}
                    </HStack>
                    {editingCommentId === comment.id ? (
                      <Input
                        value={editingCommentContent}
                        onChange={(e) =>
                          setEditingCommentContent(e.target.value)
                        }
                        onKeyPress={(e) => {
                          if (e.key === 'Enter' && !e.shiftKey) {
                            e.preventDefault();
                            handleSaveEdit(comment.id);
                          }
                        }}
                        bg="white"
                        borderColor="gray.300"
                        rounded="3xl"
                        _focus={{
                          borderColor: 'blue.300',
                          boxShadow: '0 0 0 1px #A4B8FB',
                        }}
                      />
                    ) : (
                      <Text
                        textStyle="body-md"
                        color="gray.800"
                        whiteSpace="pre-wrap"
                        lineHeight="1.8"
                      >
                        {comment.content}
                      </Text>
                    )}
                    <HStack gap={4}>
                      <HStack
                        gap={2}
                        cursor="pointer"
                        onClick={() =>
                          handleCommentLikeClick(
                            comment.id,
                            Boolean(comment.is_liked)
                          )
                        }
                        opacity={commentLikeLoading === comment.id ? 0.6 : 1}
                        _hover={{ color: 'red.500' }}
                      >
                        <Icon
                          as={FaHeart}
                          boxSize="3.5"
                          color={
                            comment.is_liked ? 'brand.solid' : 'gray.300'
                          }
                        />
                        <Text textStyle="body-sm" color="gray.500">
                          {comment.likes_count}
                        </Text>
                      </HStack>
                    </HStack>
                  </VStack>
                  {index < comments.length - 1 && <Separator />}
                </Box>
              ))
            )}
          </VStack>
        </Box>
      </VStack>

      {/* 게시글 삭제 확인 모달 */}
      <DeleteConfirmModal
        isOpen={isDeleteModalOpen}
        onClose={handleDeleteCancel}
        onConfirm={handleDeleteConfirm}
        isDeleting={isDeleting}
        title="게시글을 삭제할까요?"
        message="삭제된 게시글은 복구할 수 없어요."
        // warningMessage="삭제된 게시글은 복구할 수 없어요."
      />

      {/* 댓글 삭제 확인 모달 */}
      <DeleteConfirmModal
        isOpen={deleteCommentModalOpen}
        onClose={handleDeleteCommentCancel}
        onConfirm={handleDeleteCommentConfirm}
        isDeleting={isDeletingComment}
        title="댓글을 삭제할까요?"
        message="삭제된 댓글은 복구할 수 없어요."
        // warningMessage="삭제된 댓글은 복구할 수 없습니다."
      />

      {/* 이미지 뷰어 모달 */}
      {postData?.attachments && (
        <ImageViewerModal
          isOpen={isImageViewerOpen}
          onClose={() => setIsImageViewerOpen(false)}
          images={postData.attachments
            .filter((attachment) => attachment.file_type === 'image')
            .map((attachment) => attachment.file_url)}
          initialIndex={imageViewerIndex}
        />
      )}
    </Container>
  );
};

export default CommunityPostDetailPage;
