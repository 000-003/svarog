#!/bin/bash
export LD_PRELOAD=""
exec proxychains4 -f /home/user1808/opencode_context/proxychains-pentest.conf "$@"
