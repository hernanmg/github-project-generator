from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.create_project(
    "GPG Context Test"
)

print(project)