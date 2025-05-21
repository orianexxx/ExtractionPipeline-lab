#!/bin/bash

# Define the JOB_INPUT JSON string.
# The double quotes INSIDE this string must be escaped because this whole string
# will become the *value* of another JSON key.
JOB_INPUT_JSON_PAYLOAD='[{\"platform\":\"instagram\", \"code\":\"DItvhtuNp3S\"}, {\"platform\":\"instagram\", \"code\":\"DHCGVSRSHIZ\"}, {\"platform\":\"instagram\", \"code\":\"DHeBFLmNZxg\"}, {\"platform\":\"instagram\", \"code\":\"DltuHThtEj2\"}, {\"platform\":\"instagram\", \"code\":\"DI4OwIVNDZb\"}, {\"platform\":\"instagram\", \"code\":\"DI9qE0xvyy1\"}, {\"platform\":\"instagram\", \"code\":\"DI9EtaEpVHE\"}, {\"platform\":\"instagram\", \"code\":\"DI8F7Rfz2M5\"}, {\"platform\":\"instagram\", \"code\":\"DI7V6wOvw7S\"}, {\"platform\":\"instagram\", \"code\":\"DI3bolRzbRS\"}]'

# Construct the container overrides JSON using the variable
# The $JOB_INPUT_JSON_PAYLOAD is embedded as a string value, so its internal quotes are already escaped.
CONTAINER_OVERRIDES_JSON=$(cat <<EOF
{
  "environment": [
    {
      "name": "JOB_INPUT",
      "value": "$JOB_INPUT_JSON_PAYLOAD"
    }
  ]
}
EOF
)

aws batch submit-job \
    --job-name test-extraction-job-10videos \
    --job-queue ExtractionGPU_Queue \
    --job-definition ExtractionGPU_JobDef \
    --container-overrides "$CONTAINER_OVERRIDES_JSON" \
    --region us-east-1
