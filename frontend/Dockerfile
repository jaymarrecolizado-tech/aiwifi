# Frontend Dockerfile
FROM node:18-alpine AS build
WORKDIR /app
COPY package.json /app/package.json
COPY tsconfig.json /app/tsconfig.json
COPY vite.config.ts /app/vite.config.ts
COPY index.html /app/index.html
COPY src /app/src
RUN npm ci && npm run build

FROM node:18-alpine
WORKDIR /app
RUN npm i -g vite
COPY --from=build /app/dist /app/dist
EXPOSE 5173
CMD ["vite", "preview", "--host", "0.0.0.0", "--port", "5173"]