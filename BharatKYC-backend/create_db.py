from app.db import Base, engine
from app.models import user  # import to register the model

print("🔨 Creating database tables...")
Base.metadata.create_all(bind=engine)
print("✅ Done! Tables created.")
