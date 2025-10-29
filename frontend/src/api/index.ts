// API 모듈 export 모음
export * from "./requests";
export * from "./posts";
export * from "./register";
export * from "./auth";

// 기본 API 클라이언트 export
export {
  getRequest,
  postRequest,
  patchRequest,
  deleteRequest,
} from "./requests";
