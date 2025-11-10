#!/bin/bash

echo "================================================"
echo "🧪 BlogFast Backend Test Suite"
echo "================================================"
echo ""

echo "📊 Running All Tests with Coverage..."
echo "---------------------------------------"
python -m pytest tests/ \
    -v \
    --cov=. \
    --cov-report=html \
    --cov-report=term-missing \
    --html=test-report.html \
    --self-contained-html

echo ""
echo "================================================"
echo "✅ Test Execution Complete!"
echo "================================================"
echo ""
echo "📁 Reports Generated:"
echo "  - HTML Report: test-report.html"
echo "  - Coverage Report: htmlcov/index.html"
echo ""
echo "To view the HTML report:"
echo "  python -m http.server 8001 --directory ."
echo ""
echo "To run specific test types:"
echo "  pytest tests/test_unit.py         (Unit tests only)"
echo "  pytest tests/test_integration.py  (Integration tests only)"
echo "  pytest tests/test_api.py           (API tests only)"
echo ""
