# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base  # noqa
from app.models.user import User  # noqa
from app.models.vehicle import Vehicle  # noqa
from app.models.checkin import CheckIn  # noqa
from app.models.photo import Photo  # noqa
