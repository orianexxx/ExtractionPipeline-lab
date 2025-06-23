docker build -t extraction-pipeline:dev .

docker run --rm --env-file ../../../.env \
  -e JOB_INPUT="$(jq -c . test/job_input.json)" \
  -v "$HOME/.aws:/root/.aws:ro" \
  --gpus all \
  extraction-pipeline:dev
