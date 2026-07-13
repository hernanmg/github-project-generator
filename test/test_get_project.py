from gpg.container import ApplicationContainer

container = ApplicationContainer()

project = container.project_repository.get_project(3)

print(project)