import com.thoughtworks.gauge.BeforeScenario;
import com.thoughtworks.gauge.AfterScenario;
import com.thoughtworks.gauge.Step;
import io.github.bonigarcia.wdm.WebDriverManager;
import org.junit.jupiter.api.Assertions;
import org.openqa.selenium.By;
import org.openqa.selenium.Keys;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import java.util.Map;

public class FormSteps {
    private static WebDriver driver;

    @BeforeScenario
    public void setUp() {
        WebDriverManager.chromedriver().setup();
        driver = new ChromeDriver();
        driver.get("https://demoqa.com/automation-practice-form");
        driver.manage().window().maximize();
    }

    @AfterScenario
    public void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }

    private static Map<String, Map<String, String>> elements;
    private static Map<String, String> values;

    static {
        try {
            com.fasterxml.jackson.databind.ObjectMapper mapper = new com.fasterxml.jackson.databind.ObjectMapper();
            java.io.InputStream valueStream = FormSteps.class.getClassLoader().getResourceAsStream("value-infos/values.json");
            java.io.InputStream elementStream = FormSteps.class.getClassLoader().getResourceAsStream("element,infos/elements.json");
            values = mapper.readValue(valueStream, Map.class);
            elements = mapper.readValue(elementStream, Map.class);
        } catch (Exception e) {
            throw new RuntimeException("JSON dosyalari okumadi", e);
        }

    }

    private By getLocator(String key) {
        Map<String, String> locatorData = elements.get(key);
        String type = locatorData.get("type");
        String value = locatorData.get("value");

        return switch (type.toLowerCase()) {
            case "id" -> By.id(value);
            case "xpath" -> By.xpath(value);
            case "class" -> By.className(value);
            case "css" -> By.cssSelector(value);
            default -> throw new IllegalArgumentException("Desteklenmeyen locator turu: " + type);
        };
    }

    private org.openqa.selenium.WebDriver getDriver() {
        return driver;
    }

    private WebElement find(String key) {
        return FormSteps.driver.findElement(getLocator(key));
    }

    private void wait(int seconds) {
        try {
            Thread.sleep(seconds * 1000L);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    @Step("Enter firstName <name>")
    public void enterFirstName(String name) {
        WebElement element = find("firstName");
        element.clear();
        element.sendKeys(name);
    }
    @Step("Enter lastName <surname>")
    public void enterLastName(String surname) {
        WebElement element = find("lastName");
        element.clear();
        element.sendKeys(surname);
    }
    @Step("Enter userEmail <email>")
    public void enterUserEmail(String email) {
        WebElement element = find("userEmail");
        element.clear();
        element.sendKeys(email);
    }
    @Step("Enter userNumber <number>")
    public void enterUserNumber(String number) {
        WebElement element = find("userNumber");
        element.clear();
        element.sendKeys(number);
    }
    @Step("Enter currentAddress <address>")
    public void enterCurrentAddress(String address) {
        WebElement element = find("currentAddress");
        element.clear();
        element.sendKeys(address);
    }
    @Step("Click submit button")
    public void clickSubmitButton() {
        find("submit").click();
    }
    @Step("Check form submission")
    public void checkFormSubmission() {
        WebElement modal = find("example-modal-sizes-title-lg");
        Assertions.assertTrue(modal.isDisplayed(), "Form submission modal is not displayed");
    }
    @Step("Close the form submission modal")
    public void closeFormSubmissionModal() {
        find("closeLargeModal").click();
    }

}





