class Employee:
        # Initializing (constructor)
        def _int_(self):
            print('Employe created.')

        # Deleting (Destructor)
        def _del_(self):
            print('Destructor called, Employee deleted.')


obj = Employee()
del obj