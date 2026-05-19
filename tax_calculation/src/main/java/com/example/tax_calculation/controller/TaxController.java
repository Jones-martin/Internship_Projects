package com.example.tax_calculation.controller;

import com.example.tax_calculation.model.TaxRequest;
import com.example.tax_calculation.model.TaxResponse;
import com.example.tax_calculation.service.TaxService;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/tax")
@CrossOrigin(origins = "*")
public class TaxController {

    private final TaxService taxService;

    public TaxController(TaxService taxService) {
        this.taxService = taxService;
    }

    @PostMapping("/calculate")
    public TaxResponse calculate(@RequestBody TaxRequest request) {
        return taxService.calculate(request);
    }
}
