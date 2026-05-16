FROM node:18-alpine

WORKDIR /app

COPY Frontend/package*.json ./

RUN npm ci --only=production

COPY Frontend/src ./src
COPY Frontend/public ./public
COPY Frontend/vite.config.js .
COPY Frontend/tsconfig.json .
COPY Frontend/index.html .

RUN npm run build

FROM node:18-alpine

RUN npm install -g serve

WORKDIR /app

COPY --from=builder /app/dist ./dist

EXPOSE 3000

CMD ["serve", "-s", "dist", "-l", "3000"]
