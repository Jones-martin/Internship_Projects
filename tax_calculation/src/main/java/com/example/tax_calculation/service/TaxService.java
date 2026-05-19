package com.example.tax_calculation.service;

import com.example.tax_calculation.model.TaxRequest;
import com.example.tax_calculation.model.TaxResponse;
import org.springframework.stereotype.Service;

/*
 * FY 2025-26 (AY 2026-27) — Income Tax Rules as of May 2025
 * ------------------------------------------------------------------
 * NEW REGIME (Budget 2025 — Default)
 *   Slab                  Rate
 *   ₹0        – ₹4,00,000   0%
 *   ₹4,00,001 – ₹8,00,000   5%
 *   ₹8,00,001 – ₹12,00,000  10%
 *   ₹12,00,001– ₹16,00,000  15%
 *   ₹16,00,001– ₹20,00,000  20%
 *   ₹20,00,001– ₹24,00,000  25%
 *   Above ₹24,00,000         30%
 *   Section 87A : Income ≤ ₹12,00,000 → full rebate (tax = 0)
 *
 * OLD REGIME
 *   Slab                  Rate
 *   ₹0        – ₹2,50,000   0%
 *   ₹2,50,001 – ₹5,00,000   5%
 *   ₹5,00,001 – ₹10,00,000  20%
 *   Above ₹10,00,000         30%
 *   Section 87A : Income ≤ ₹5,00,000 → rebate up to ₹12,500
 *
 * BOTH REGIMES
 *   Health & Education Cess : 4% on tax after rebate
 * ------------------------------------------------------------------
 */
@Service
public class TaxService {

    private static final double CESS_RATE = 0.04;

    public TaxResponse calculate(TaxRequest request) {
        double income = request.getIncome();
        String regime = request.getRegime();

        double tax;
        boolean rebateApplied;

        if ("old".equalsIgnoreCase(regime)) {
            double rawTax = oldRegimeSlabs(income);
            tax = applyOldRegimeRebate(income, rawTax);
            rebateApplied = rawTax > 0 && tax == 0;
        } else {
            double rawTax = newRegimeSlabs(income);
            rebateApplied = income <= 1_200_000 && rawTax > 0;
            tax = rebateApplied ? 0 : rawTax;
        }

        // 4% Health & Education Cess applied on tax after rebate
        double cess = Math.round(tax * CESS_RATE * 100.0) / 100.0;

        return new TaxResponse(income, tax, cess, regime, rebateApplied);
    }

    // New Regime slabs — Budget 2025 (₹4L basic exemption)
    private double newRegimeSlabs(double income) {
        if (income <= 400_000)   return 0;
        if (income <= 800_000)   return (income - 400_000) * 0.05;
        if (income <= 1_200_000) return 20_000 + (income - 800_000) * 0.10;
        if (income <= 1_600_000) return 60_000 + (income - 1_200_000) * 0.15;
        if (income <= 2_000_000) return 120_000 + (income - 1_600_000) * 0.20;
        if (income <= 2_400_000) return 200_000 + (income - 2_000_000) * 0.25;
        return 300_000 + (income - 2_400_000) * 0.30;
    }

    // Old Regime slabs — unchanged (₹2.5L basic exemption)
    private double oldRegimeSlabs(double income) {
        if (income <= 250_000)   return 0;
        if (income <= 500_000)   return (income - 250_000) * 0.05;
        if (income <= 1_000_000) return 12_500 + (income - 500_000) * 0.20;
        return 112_500 + (income - 1_000_000) * 0.30;
    }

    // Old Regime Section 87A — rebate up to ₹12,500 for income ≤ ₹5,00,000
    private double applyOldRegimeRebate(double income, double tax) {
        if (income <= 500_000) {
            return Math.max(0, tax - 12_500);
        }
        return tax;
    }
}
