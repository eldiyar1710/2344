#!/bin/bash

# Robot project directory
ROBOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Set environment variables
export CYCLONEDDS_HOME="$ROBOT_DIR/cyclonedds/install"
export PYTHONPATH="$ROBOT_DIR:$ROBOT_DIR/unitree_sdk2_python"

echo "=== Robot Project Setup ==="
echo "Working directory: $ROBOT_DIR"
echo "CYCLONEDDS_HOME: $CYCLONEDDS_HOME"
echo ""

if [ $# -eq 0 ]; then
    echo "Usage:"
    echo "  ./run.sh signature  - Run the Tashenev University signature script"
    echo "  ./run.sh brain      - Run the AI brain (requires API key)"
    exit 1
fi

case "$1" in
    signature)
        echo "Running Tashenev University signature..."
        python3 "$ROBOT_DIR/tashenev_signature.py" "${@:2}"
        ;;
    brain)
        echo "Running AI brain..."
        python3 "$ROBOT_DIR/ai_brain.py" "${@:2}"
        ;;
    *)
        echo "Unknown command: $1"
        exit 1
        ;;
esac
