#### 

#### 

#### websites:

* FastpeopleSearch
* Intelius
* Whitepages



-----

#### 

#### libraries required:

* selenium
* pandas
* openpyxl
* mysql-connector-python



-----



#### -- steps to execute the project:

-open the project folder

-create virtual environment

-activate virtual environment

-install required libraries

-make sure mysql server is running

-create database and table

-run main.py to generate json

-run insert script to store data in mysql



-----





virtual environment setup steps (powershell):



go to project folder:

cd path\_to\_project\_folder



create virtual environment using python 3.11:

py -3.11 -m venv venv



allow powershell to run scripts(only for this session):

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass



activate virtual environment:

venv\\Scripts\\Activate.ps1



verify python version:

python --version

(expected: Python 3.11)



upgrade pip:

python -m pip install --upgrade pip



install required libraries with versions:



pip install selenium==4.16.0

pip install pandas==2.1.4

pip install openpyxl==3.1.2

pip install mysql-connector-python==8.2.0



verify libraries installation:



python -c "import selenium, pandas, openpyxl, mysql.connector; print('OK')"

done



------------

commands required: 

cd data-scraping-task

# create virtual environment using python 3.11
py -3.11 -m venv venv

# allow powershell to run scripts (current session only)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# activate virtual environment
venv\Scripts\Activate.ps1

# verify python version
python --version (3.11 is required)

# upgrade pip
python -m pip install --upgrade pip

# install required libraries
pip install selenium==4.16.0
pip install pandas==2.1.4
pip install openpyxl==3.1.2
pip install mysql-connector-python==8.2.0

# verify library installation
python -c "import selenium, pandas, openpyxl, mysql.connector; print('OK')"

# run crawler to generate json output
python main.py

# insert json data into mysql database
python -m database.insert_from_json



