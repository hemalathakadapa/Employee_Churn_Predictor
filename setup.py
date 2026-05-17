from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    ఈ ఫంక్షన్ requirements.txt ఫైల్ నుండి ప్యాకేజీల లిస్ట్‌ను రీడ్ చేస్తుంది
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        # ప్రతి లైన్ చివర ఉన్న \n (న్యూ లైన్) ని తీసేయడానికి
        requirements = [req.replace("\n", "") for req in requirements]

        # ఒకవేళ requirements.txt లో '-e .' ఉంటే దాన్ని లిస్ట్ నుండి తీసేస్తాం
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
            
    return requirements

setup(
    name='Employee_Churn_Predictor',
    version='0.0.1',
    author='Hemalatha',
    author_email='hemalatha85k@gmail.com', # నీ ఈమెయిల్ ఇక్కడ ఇచ్చుకోవచ్చు
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)