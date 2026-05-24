@echo off
javac --module-path "C:\openjfx-25.0.2_windows-x64_bin-sdk\javafx-sdk-25.0.2\lib" --add-modules javafx.controls,javafx.fxml,javafx.graphics,javafx.web -d bin -cp bin src/com/citydamage/app/*.java
java --module-path "C:\openjfx-25.0.2_windows-x64_bin-sdk\javafx-sdk-25.0.2\lib" --add-modules javafx.controls,javafx.fxml,javafx.graphics,javafx.web -cp "bin;resources" com.citydamage.app.MainApp
