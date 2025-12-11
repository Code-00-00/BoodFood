from flask_socketio import SocketIO

# Global SocketIO instance used across the app
# It will be initialized with the Flask app via `socketio.init_app(app, ...)` in `app.create_app()`
socketio = SocketIO()


# Optional simple event handlers for debugging
@socketio.on('connect')
def handle_connect():
    print('Client connected to Socket.IO')


@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected from Socket.IO')
