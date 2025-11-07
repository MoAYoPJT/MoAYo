# Stage 1: Build the frontend application
FROM node:18-alpine AS build-frontend

WORKDIR /app/frontend

ARG VITE_APP_ENV
ARG VITE_BASE_URL
ARG VITE_USE_MOCK_API

ENV VITE_APP_ENV=$VITE_APP_ENV
ENV VITE_BASE_URL=$VITE_BASE_URL
ENV VITE_USE_MOCK_API=$VITE_USE_MOCK_API

COPY frontend/package*.json .
RUN npm install

COPY frontend/. .
RUN npm run build --force

# Stage 2: Serve with Nginx
FROM nginx:1.28.0-alpine

# Copy the built frontend from the previous stage
COPY --from=build-frontend /app/frontend/dist /usr/share/nginx/html

# Copy the Nginx configuration file
COPY nginx/nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
EXPOSE 443

CMD ["nginx", "-g", "daemon off;"]