import { getRequest, patchRequest } from './requests';

export interface CommunityTopicSimpleResponse {
  id: number;
  name: string;
}

export interface CommunityTopicResponse extends CommunityTopicSimpleResponse {
  interest_count: number;
}

export interface TopicInterestSyncResponse {
  user_id: number;
  synced_topic_ids: number[];
}

interface TopicInterestSyncRequest {
  topic_ids: number[];
}

export const getAllCommunityTopics = async (): Promise<
  CommunityTopicResponse[]
> => {
  return await getRequest<CommunityTopicResponse[]>(
    '/community/topics-interest'
  );
};

export const getMyCommunityTopics = async (): Promise<
  CommunityTopicResponse[]
> => {
  return await getRequest<CommunityTopicResponse[]>('/community/my-interest');
};

export const syncMyCommunityTopics = async (
  topicIds: number[]
): Promise<TopicInterestSyncResponse> => {
  return await patchRequest<
    TopicInterestSyncResponse,
    TopicInterestSyncRequest
  >('/community/my-interest', {
    topic_ids: topicIds,
  });
};
