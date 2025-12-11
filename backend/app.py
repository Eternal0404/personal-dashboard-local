from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.notes import router as notes_router
from routes.todos import router as todos_router
from routes.monitor import router as monitor_router
from routes.quotes import router as quotes_router
from routes.weather import router as weather_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notes_router, prefix="/notes", tags=["notes"])
app.include_router(todos_router, prefix="/todos", tags=["todos"])
app.include_router(monitor_router, prefix="/system", tags=["system"])
app.include_router(quotes_router, prefix="/quotes", tags=["quotes"])
app.include_router(weather_router, prefix="/weather", tags=["weather"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)