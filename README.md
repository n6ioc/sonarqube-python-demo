# Python SonarQube Demo

مشروع Python تجريبي جاهز ومُصمم خصيصاً لتوضيح قدرات **SonarQube** بشكل عملي وقابل للتكرار (الأخطاء البرمجية، الثغرات الأمنية، نقاط المراجعة الأمنية، التعقيد المعرفي، تكرار الكود، وتغطية الاختبارات).

## خطوات التشغيل وإعادة الفحص
1. شغّل SonarQube عبر `StartSonar.bat` وانتظر حتى يعمل على `http://localhost:9000`.
2. ثبّت المتطلبات:
   ```powershell
   pip install -r requirements.txt
   ```
3. شغّل الاختبارات وتوليد تقرير التغطية:
   ```powershell
   pytest --cov=src --cov-report=xml:coverage.xml
   ```
4. شغّل الفحص وأرسله إلى SonarQube:
   ```powershell
   pysonar "-Dsonar.host.url=http://localhost:9000" "-Dsonar.token=YOUR_TOKEN"
   ```
