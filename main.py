# This entrypoint file can be used in development.
# It will run the demographic data analyzer and then run the tests.

import demographic_data_analyzer
from unittest import main

demographic_data_analyzer.calculate_demographic_data()

main(module="test_module", exit=False)
