# Loan Payment Calculator

## tree
```
polly
│   docker-compose.yml
│   Makefile
│   README.md 
├───.devcontainer
│       devcontainer.json
│       Dockerfile
├───back
│   │   .dockerignore
│   │   .env
│   │   .env.sample
│   │   .flake8
│   │   .gitignore
│   │   .http
│   │   manage.py
│   │   poetry.lock
│   │   pyproject.toml
│   ├───api
│   │   │   urls.py
│   │   │   __init__.py
│   │   └───v1
│   │       │   urls.py
│   │       │   __init__.py
│   │       └───mortgage
│   │               serializers.py
│   │               views.py
│   │               __init__.py
│   ├───build
│   │       Dockerfile
│   │       entrypoint-dev.sh
│   │       entrypoint.sh
│   │       gunicorn.conf.py
│   ├───common
│   │       models.py
│   │       viewset.py
│   │       __init__.py
│   ├───config
│   │       asgi.py
│   │       settings.py
│   │       urls.py
│   │       wsgi.py
│   │       __init__.py
│   ├───mortgage
│   │   │   admin.py
│   │   │   apps.py
│   │   │   models.py
│   │   │   __init__.py
│   │   ├───migrations
│   │   │       0001_initial.py
│   │   │       __init__.py
│   │   └───services
│   │           mortgage_service.py
│   │           __init__.py
│   └───tests
│       │   conftest.py
│       │   __init__.py
│       └───api
│           │   __init__.py
│           └───v1
│               │   __init__.py
│               └───mortgage
│                       test_views.py
│                       __init__.py
└───front
    │   .browserslistrc
    │   .editorconfig
    │   .gitignore
    │   Dockerfile
    │   index.html
    │   package.json
    │   tsconfig.json
    │   tsconfig.node.json
    │   vite.config.ts
    │   yarn.lock
    ├───public
    │       favicon.ico
    └───src
        │   App.vue
        │   main.ts
        │   vite-env.d.ts
        ├───assets
        ├───components
        │       Button.vue
        │       CustomInput.vue
        │       Layout.vue
        │       MainPanel.vue
        │       SidePanel.vue
        │       Table.vue
        │       Title.vue
        ├───pages
        │       LoanPaymentCalculator.vue
        ├───plugins
        │       index.ts
        │       vuetify.ts
        ├───services
        │       apiClient.ts
        │       mortgageApiService.ts
        └───utils
                caseHelpers.ts
```

### Front structure
Default file structure for Vue project. Component Driven Design to create generic components for reusability.
`src` contains:
* `assets` - public assets
* `components` - generic components
* `pages` - page representation of views, assembled from `components`
* `plugins` - for vue plugins
* `utils` - utilities, like validations, transformers


### Back structure
Common Django structure with some adjustments:
* `api` - a package used to collect all api accoring to routing
* `build` - any files related to building projects, entrypoints, Dockerfiles, configs
* `common` - package with utilities that are used across all application
* `config` - default django main package
* `mortgage` - django app with model 
* `tests` - unit tests for application
