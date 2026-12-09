# 소개 페이지: 빌드 없음 (정적 HTML/CSS, JS 없음)
# root 가 아닌 nginx 사용자(101)로 8080 에서 실행
FROM nginxinc/nginx-unprivileged:1.29-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY public/ /usr/share/nginx/html/
EXPOSE 8080
