import { getRequest, postRequest } from './requests';

export type NotificationItem = {
  id: number;
  announcement_id: number;
  keyword_id?: number | null;
  status: string;
  created_at: string;
  sent_at?: string | null;
  announcement_title?: string | null;
  keyword_name?: string | null;
};

export type NotificationListResponse = {
  notifications: NotificationItem[];
};

export const getNotifications = async (): Promise<NotificationListResponse> => {
  return getRequest<NotificationListResponse>('/notifications/notifications');
};

export type NotificationMarkReadRequest = {
  notification_ids: number[];
};

export type NotificationMarkReadResponse = {
  marked_notification_ids: number[];
  created_at: string;
};

export const markNotificationsRead = async (
  notificationIds: number[]
): Promise<NotificationMarkReadResponse> => {
  return postRequest<NotificationMarkReadResponse, NotificationMarkReadRequest>(
    '/notifications/notifications/mark-read',
    {
      notification_ids: notificationIds,
    }
  );
};
