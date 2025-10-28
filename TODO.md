# TODO: Implement WebSocket Real-Time Updates

## Steps to Complete

- [x] Update requirements.txt to include Flask-SocketIO and python-socketio
- [x] Modify app.py to integrate SocketIO for WebSocket support
- [x] Update pipeline.py to emit new article events via SocketIO after adding articles
- [x] Change scheduler.py to run pipeline every 1 second instead of 30 seconds
- [x] Update templates/index.html to use SocketIO client for real-time updates instead of polling
- [x] Test the WebSocket implementation locally
- [x] Verify deployment compatibility (ensure Heroku or target platform supports WebSockets)

## Notes
- WebSockets provide true real-time updates without constant polling
- Reduces server load and provides instant updates to clients
- Ensure all dependencies are installed before testing
