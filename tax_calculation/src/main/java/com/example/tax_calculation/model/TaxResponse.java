package com.example.tax_calculation.model;

public class TaxResponse {

    private double income;
    private double taxBeforeCess;
    private double cess;
    private double totalTax;
    private double netIncome;
    private double effectiveRate;
    private String regime;
    private boolean rebateApplied;

    public TaxResponse(double income, double taxBeforeCess, double cess, String regime, boolean rebateApplied) {
        this.income         = income;
        this.taxBeforeCess  = taxBeforeCess;
        this.cess           = cess;
        this.totalTax       = taxBeforeCess + cess;
        this.netIncome      = income - this.totalTax;
        this.effectiveRate  = income > 0 ? Math.round((this.totalTax / income) * 10000.0) / 100.0 : 0;
        this.regime         = regime;
        this.rebateApplied  = rebateApplied;
    }

    public double getIncome()        { return income; }
    public double getTaxBeforeCess() { return taxBeforeCess; }
    public double getCess()          { return cess; }
    public double getTotalTax()      { return totalTax; }
    public double getNetIncome()     { return netIncome; }
    public double getEffectiveRate() { return effectiveRate; }
    public String getRegime()        { return regime; }
    public boolean isRebateApplied() { return rebateApplied; }
}
