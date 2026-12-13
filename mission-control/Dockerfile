# hackbot mission control — dashboard + API for every agent, finding, subdomain and screenshot.
# The image holds only Python; the hackbot code and data are bind-mounted (see docker-compose.yml),
# so `git pull` / new findings show up without rebuilding. No tools, no target traffic in here.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HACKBOT_C2_BIND=0.0.0.0 HACKBOT_C2_PORT=5000
WORKDIR /hackbot
EXPOSE 5000
HEALTHCHECK --interval=20s --timeout=4s --retries=3 \
  CMD python3 -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:5000/api/health',timeout=3)" || exit 1
CMD ["python3", "/hackbot/bin/c2", "serve", "--port", "5000"]
