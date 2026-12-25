from fastapi import FastAPI
from app.db.initialize import initialize_db
from app.db.schema import create_urls_table
from app.routes import url_router
from app.routes import redirect_router


initialize_db()
create_urls_table()


app = FastAPI(
  title="URL Shortener API",
  version="1.0.0",
)

app.include_router(url_router.router)
app.include_router(redirect_router.router)