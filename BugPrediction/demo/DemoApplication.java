package com.example.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

@SpringBootApplication
@RestController
public class DemoApplication {

    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }

    // 🔐 API with 403 Error Simulation
    @GetMapping("/api/data")
    public ResponseEntity<String> getData(
            @RequestHeader(value = "Authorization", required = false) String token) {

        // ❌ Trigger 403 error
        if (token == null || !token.equals("valid-token")) {
            return ResponseEntity.status(403)
                    .body("403 Forbidden - API Bug (Authorization Failed)");
        }

        // ✅ Success
        return ResponseEntity.ok("Data Success ✅");
    }

    // 🧠 Bug Prediction (simple logic)
    @GetMapping("/monitor")
    public String checkBug() {

        int statusCode = 403; // simulate detected error

        if (statusCode == 403) {
            return "Bug Prediction: API Bug → Authorization Issue (Mobile)";
        }

        return "No Bug";
    }
}