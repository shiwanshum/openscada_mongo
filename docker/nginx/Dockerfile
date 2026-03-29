FROM nginx

RUN rm /etc/nginx/conf.d/default.conf

COPY nginx.conf /etc/nginx/conf.d

# RUN chown -R "$USER":www-data /static && chmod -R 0755 /static
