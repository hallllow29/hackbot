# Copy to env.sh and fill in:  cp env.example.sh env.sh && source env.sh

# Caido (proxy and API share one listener)
export CAIDO_PROXY="127.0.0.1:8080"
export CAIDO_API="http://127.0.0.1:8080/graphql"
# Only needed for `caido history` / `caido gql`. In Caido: DevTools > Console >
#   localStorage.getItem('CAIDO_ACCESS_TOKEN')
export CAIDO_TOKEN=""

# Client-side request/sec ceiling for all target traffic
export HACKBOT_RPS="1"
# Identification header if the program requires one, e.g. "X-Bug-Bounty: <your-handle>"
export HACKBOT_BB_HEADER=""

# Cheap worker (opencode), "provider/model", e.g. openrouter/deepseek/deepseek-chat
export WORKER_MODEL=""

# Strix (optional, wrapped by bin/strix-safe)
export STRIX_LLM=""
export LLM_API_KEY=""
export STRIX_MAX_BUDGET="10"
export STRIX_MAX_TURNS="250"

export PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/bin:$PATH"

# Blind-XSS collector YOU own (self-hosted XSS Hunter / ezXSS), used by xss-agent only where allowed
export XSS_COLLECTOR=""
