import pytest
import softest

from pages.amazon_home_page import amazon_home_page
from pages.yatra_launch_page import LaunchPage
from ddt import ddt, data, file_data, unpack
from utilities.utils import Utils


@pytest.mark.usefixtures("setup")
@ddt
class TestSearchAndVerifyFilter(softest.TestCase):
    log = Utils.custom_logger()
    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.lp = LaunchPage(self.driver)
        self.ut = Utils()
        self.ah=amazon_home_page(self.driver)

    # @file_data("../testdata/testdata.json")
    # @file_data("../testdata/testyml.yaml")
    # @data(*Utils.read_data_from_excel("C:\\python-selenium\\TestFrameworkDemo\\testdata\\tdataexcel.xlsx", "Sheet1"))
   # @data(*Utils.read_data_from_csv("C:\\Users\\91903\\PycharmProjects\\selenium-python-automation-framework-code\\testdata\\tdatacsv.csv"))
    #@data(("New  Dehli","JFK","24/8/216","2 Stops"))
   # @unpack
    # def test_search_flights_1_stop(self, goingfrom, goingto, date, stops):
    #     search_flight_result = self.lp.searchFlights(goingfrom, goingto, date)
    #     self.lp.page_scroll()
    #     search_flight_result.filter_flights_by_stop(stops)
    #     allstops1 = search_flight_result.get_search_flight_results()
    #     self.log.info(len(allstops1))
    #     self.ut.assertListItemText(allstops1, stops)
    def  test_amazopageavigate(self):
        self.ah.search_item("laptop")


