from week4_repo.sqlalchemy_project.app.db import engine
from week4_repo.sqlalchemy_project.app.models import metadata

metadata.create_all(engine)
