from django.urls import re_path
from django.contrib import admin
from Remote_User import views as remoteuser
from a_road_accident_prediction import settings
from Service_Provider import views as serviceprovider
from django.conf.urls.static import static

urlpatterns = [
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^$', remoteuser.login, name="login"),
    re_path(r'^Register1/$', remoteuser.Register1, name="Register1"),
    re_path(r'^Predict_Road_Accident_Status/$', remoteuser.Predict_Road_Accident_Status, name="Predict_Road_Accident_Status"),
    re_path(r'^ViewYourProfile/$', remoteuser.ViewYourProfile, name="ViewYourProfile"),
    re_path(r'^serviceproviderlogin/$', serviceprovider.serviceproviderlogin, name="serviceproviderlogin"),
    re_path(r'^View_Remote_Users/$', serviceprovider.View_Remote_Users, name="View_Remote_Users"),
    re_path(r'^charts/(?P<chart_type>\w+)', serviceprovider.charts, name="charts"),
    re_path(r'^charts1/(?P<chart_type>\w+)', serviceprovider.charts1, name="charts1"),
    re_path(r'^likeschart/(?P<like_chart>\w+)', serviceprovider.likeschart, name="likeschart"),
    re_path(r'^Find_Road_Accident_Prediction_Type_Ratio/$', serviceprovider.Find_Road_Accident_Prediction_Type_Ratio, name="Find_Road_Accident_Prediction_Type_Ratio"),
    re_path(r'^likeschart1/(?P<like_chart1>\w+)', serviceprovider.likeschart1, name="likeschart1"),
    re_path(r'^Train_Test_DataSets/$', serviceprovider.Train_Test_DataSets, name="Train_Test_DataSets"),
    re_path(r'^View_All_Road_Accident_Prediction/$', serviceprovider.View_All_Road_Accident_Prediction, name="View_All_Road_Accident_Prediction"),
    re_path(r'^Download_Trained_DataSets/$', serviceprovider.Download_Trained_DataSets, name="Download_Trained_DataSets"),
    re_path(r'^get_hotspots/$', remoteuser.get_hotspots, name="get_hotspots"),
    re_path(r'^Hotspot_Prediction/$', remoteuser.Hotspot_Prediction, name="Hotspot_Prediction"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)