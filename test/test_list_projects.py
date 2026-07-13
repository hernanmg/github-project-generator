from gpg.container import ApplicationContainer

container = ApplicationContainer()

for project in container.project_repository.list_projects():
    print(project)