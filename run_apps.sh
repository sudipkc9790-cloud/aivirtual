#!/bin/bash

# AI Mental Health Therapist - Startup Script
echo "🧠 Starting AI Mental Health Therapist..."

# Activate virtual environment
source venv/bin/activate

# Function to cleanup background processes
cleanup() {
    echo "🛑 Shutting down services..."
    pkill -f "python.*api.py"
    pkill -f "streamlit.*streamlit_app.py"
    exit 0
}

# Set trap to cleanup on exit
trap cleanup SIGINT SIGTERM

# Start FastAPI backend
echo "🔌 Starting FastAPI backend on port 8000..."
python src/api.py &
BACKEND_PID=$!

# Wait for backend to start
echo "⏳ Waiting for backend to start..."
sleep 5

# Check if backend is running
if curl -s http://localhost:8000/ > /dev/null; then
    echo "✅ Backend is running on http://localhost:8000"
    echo "📚 API docs available at http://localhost:8000/docs"
else
    echo "❌ Backend failed to start"
    exit 1
fi

# Start Streamlit frontend
echo "📱 Starting Streamlit frontend on port 8501..."
streamlit run src/streamlit_app.py --server.port 8501 --server.address 0.0.0.0 &
FRONTEND_PID=$!

# Wait for frontend to start
echo "⏳ Waiting for frontend to start..."
sleep 5

# Check if frontend is running
if curl -s http://localhost:8501/ > /dev/null; then
    echo "✅ Frontend is running on http://localhost:8501"
else
    echo "❌ Frontend failed to start"
    exit 1
fi

echo ""
echo "🎉 AI Mental Health Therapist is now running!"
echo ""
echo "🌐 Access Points:"
echo "   • Frontend: http://localhost:8501"
echo "   • Backend API: http://localhost:8000"
echo "   • API Documentation: http://localhost:8000/docs"
echo ""
echo "💡 Press Ctrl+C to stop all services"

# Keep script running and monitor processes
while true; do
    if ! kill -0 $BACKEND_PID 2>/dev/null; then
        echo "❌ Backend process died"
        break
    fi
    
    if ! kill -0 $FRONTEND_PID 2>/dev/null; then
        echo "❌ Frontend process died"
        break
    fi
    
    sleep 10
done

cleanup