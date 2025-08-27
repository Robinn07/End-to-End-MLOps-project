import os 
from pathlib import Path

project_name = "src"
list_of_files = [

    f"{project_name}/__init__.py",
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/model_trainer.py",
    f"{project_name}/components/model_evaluation.py",
    f"{project_name}/components/model_pusher.py",
    f"{project_name}/configuration/__init__.py",
    f"{project_name}/configuration/mongo_db_connection.py",
    f"{project_name}/configuration/aws_connection.py",
    f"{project_name}/cloud_storage/__init__.py",
    f"{project_name}/cloud_storage/aws_storage.py",
    f"{project_name}/data_access/__init__.py",
    f"{project_name}/data_access/proj1_data.py",
    f"{project_name}/constants/__init__.py",
    f"{project_name}/entity/__init__.py",
    f"{project_name}/entity/config_entity.py",
    f"{project_name}/entity/artifact_entity.py",
    f"{project_name}/entity/estimator.py",
    f"{project_name}/entity/s3_estimator.py",
    f"{project_name}/exception/__init__.py",
    f"{project_name}/logger/__init__.py",
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/training_pipeline.py",
    f"{project_name}/pipeline/prediction_pipeline.py",
    f"{project_name}/pipeline/prediction_pipeline.py",
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/mains_utils.py",
   "app.py",
   "requirements.txt",
   "Dockerfiile",
   ".dockerignore",
   "demo.py",
   "setup.py",
   "pyproject.toml",
   "config/model.yaml",
   "config/schema.yaml",

]   

for filepath in list_of_files:
    filepath = Path(filepath) # Instead of just treating the path as a plain string,
    # it gives you methods and properties to work with paths in a cleaner way.
    filedir, filename = os.path.split(filepath) # filedir is the folder that contains the file
                                                # filename is the name of file "data_ingestion.py"
                                                #os.path.split(filepath)
    
    if filedir != "" :
        os.makedirs(filedir, exist_ok=True) # if directory doesnt exist it creates ones 
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0) : #checks if file exist or file size is 0 
        with open(filepath, "w") as f: # if both of the statements are true then this creates one 
            pass
    else:
        print(f"file already exist at : {filepath}") 

