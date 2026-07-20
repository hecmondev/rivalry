# RIVALRY MONOLITH

## Run the api

### Development mode
```
fastapi dev
```

### Production mode
```
fastapi run
```

## Scalable fastapi monolithic architecture
The architecture decided for this project which is a monolithic FastAPI project,
it's a modular monolith grouped by feature (domain) rather than by file type. 
While organizing by file type (e.g., all models in one folder, all routes in another) works for tiny apps,
a domain-driven, layered structure prevents tight coupling, makes features easy to find, and allows you
to spin out individual microservices later if your scale demands it.
```
my_fastapi_project/
├── alembic                      # Database migration files
├── app/
│   ├── main.py                  # App entry point, middleware, exception handlers
│   ├── router.py                # Combines all domain-specific routers
│   ├── middlewares/             # Some classes for the pipeline
│   ├── core/                    # Shared kernel & global configurations
│   │   ├── config.py            # Pydantic BaseSettings management
│   │   ├── database.py          # SQLAlchemy engine and session setup
│   │   ├── security.py          # JWT, hashing, and universal auth helpers
│   │   └── mixins.py            # All partial classes or mixins
│   └── features/                # The core business domains (features)
│       ├── auth/                # Example Feature Module 1
│       │   ├── router.py        # HTTP route handlers (Controllers)
│       │   ├── schemas.py       # Pydantic input/output validation models
│       │   ├── models.py        # SQLAlchemy / SQLModel database entities
│       │   ├── services.py      # Core business logic processing
│       │   └── dependencies.py  # Feature-specific FastAPI Depends providers
│       └── products/            # Example Feature Module 2
│           ├── router.py
│           ├── schemas.py
│           ├── models.py
│           ├── services.py
│           └── dependencies.py
├── tests/                       # Complete test suite mapping to app modules
├── web/                         # Frontend application
└── pyproject.toml               # Poetry/UV tool and dependency configurations
```

