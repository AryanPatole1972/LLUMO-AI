DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'assessment_db',  # database name
        'ENFORCE_SCHEMA': False,
        'CLIENT': {
            'host': 'mongodb://root:example@localhost:27017/',  # MongoDB connection string
            # Example if you use Atlas:
            # 'host': 'mongodb+srv://<username>:<password>@cluster0.mongodb.net/assessment_db?retryWrites=true&w=majority',
        }
    }
}
