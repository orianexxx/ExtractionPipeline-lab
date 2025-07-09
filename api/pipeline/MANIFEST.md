# Project Organization Manifest

This document describes the current organization of the Pipeline API project structure.

## Current Project Structure

```
pipeline/
├── src/                           # Source code
│   ├── __init__.py
│   ├── api/                       # API layer
│   │   ├── __init__.py
│   │   ├── app.py                 # FastAPI application
│   │   ├── main.py                # Application entry point
│   │   └── controllers/           # API controllers/routes
│   ├── core/                      # Core business logic
│   │   ├── __init__.py
│   │   ├── background/            # Background tasks
│   │   └── models/                # Data models
│   └── utils/                     # Utility functions
│       └── __init__.py
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── unit/                      # Unit tests
│   │   └── __init__.py
│   ├── integration/               # Integration tests
│   │   └── __init__.py
│   └── e2e/                       # End-to-end tests
│       └── __init__.py
├── config/                        # Configuration files
│   ├── requirements.txt           # Production dependencies
│   ├── requirements-dev.txt       # Development dependencies
│   ├── .env.sample               # Environment variables template
│   ├── pytest.ini               # Test configuration
│   └── setup.cfg                 # Code quality configuration
├── deploy/                        # Deployment files
│   ├── docker/                    # Docker configuration
│   │   └── Dockerfile
│   └── kubernetes/                # Kubernetes manifests
├── scripts/                       # Utility scripts
│   ├── deploy.sh
│   ├── deploy-to-eks.sh
│   ├── run-dev.sh
│   ├── run-tests.sh
│   └── setup-project.sh
├── docs/                          # Documentation
│   ├── api/                       # API documentation
│   ├── deployment/                # Deployment guides
│   └── development/               # Development documentation
├── examples/                      # Example files and requests
├── .github/workflows/             # CI/CD workflows
├── .output/                       # Generated outputs (logs, reports, etc.)
├── auth/                          # Authentication modules
├── main.py                        # Application entry point
├── requirements.txt               # Root requirements file
└── README.md                      # Project documentation
```

## Directory Structure Description

### Source Code (`src/`)

- **`src/api/`**: API layer containing FastAPI application, main entry point, and API controllers
- **`src/core/`**: Core business logic including background tasks and data models
- **`src/utils/`**: Utility functions and helper modules

### Testing (`tests/`)

- **`tests/unit/`**: Fast, isolated unit tests
- **`tests/integration/`**: Integration tests with external dependencies
- **`tests/e2e/`**: End-to-end tests simulating real usage scenarios

### Configuration (`config/`)

- **`requirements.txt`**: Production dependencies
- **`requirements-dev.txt`**: Development dependencies
- **`.env.sample`**: Environment variables template
- **`pytest.ini`**: Test configuration
- **`setup.cfg`**: Code quality configuration

### Deployment (`deploy/`)

- **`deploy/docker/`**: Docker configuration files
- **`deploy/kubernetes/`**: Kubernetes manifests and deployment files

### Scripts (`scripts/`)

- **`deploy.sh`**: Deployment script
- **`deploy-to-eks.sh`**: EKS deployment automation
- **`run-dev.sh`**: Development server startup
- **`run-tests.sh`**: Test runner
- **`setup-project.sh`**: Project setup automation

### Documentation (`docs/`)

- **`docs/api/`**: API documentation and specifications
- **`docs/deployment/`**: Deployment guides and procedures
- **`docs/development/`**: Development documentation and guides

### Examples (`examples/`)

Contains sample requests, test data, and example usage files.

### Root Level Files

- **`main.py`**: Application entry point
- **`requirements.txt`**: Root requirements file
- **`README.md`**: Project documentation

## Project Architecture

### Separation of Concerns

The project follows a clear separation of concerns:

1. **API Layer**: Handles HTTP requests, routing, and response formatting
2. **Core Layer**: Contains business logic, data models, and background processing
3. **Configuration**: Centralized configuration management
4. **Testing**: Comprehensive test coverage across different test types
5. **Deployment**: Production-ready deployment configurations

### Import Structure

- Controllers: `from src.api.controllers.jobs`
- Models: `from src.core.models.job`
- Background tasks: `from src.core.background.tasks`
- Utilities: `from src.utils.helpers`

### Standards Followed

- **Python Package Structure**: Standard `src/` layout
- **Testing Best Practices**: Separate unit, integration, and e2e tests
- **Configuration Management**: Centralized configuration
- **Documentation Standards**: Clear separation of concerns
- **Deployment Patterns**: Industry-standard deployment structure

## Development Workflow

### Running the Application

```bash
python main.py
```

### Running Tests

```bash
pytest tests/
```

### Development Setup

```bash
./scripts/setup-project.sh
```

### Deployment

```bash
./scripts/deploy.sh
```

This structure ensures maintainability, scalability, and follows modern Python development best practices.
