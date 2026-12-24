FROM nginx:alpine
COPY index.html config.js /usr/share/nginx/html/
COPY images /usr/share/nginx/html/images
