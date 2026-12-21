# MembraneLab

An early-stage open-source toolkit for membrane separation research. Includes flux, pure-water permeance, rejection, replicate statistics, linear calibration, reagent calculations, and CSV/XLSX plotting/export. Example data are synthetic, not experimental results.

## Run / 运行
Python 3.10–3.12 recommended.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests / 测试
```sh
python -m unittest -v
```

Flux = 600 × volume (mL) / area (cm²) / time (min). Rejection = 100 × (1 − Cp/Cf). Verify units, calibration range, and experimental conditions before reporting results. Pure-water permeance uses net driving pressure; mixed feeds may require osmotic-pressure corrections.

本工具为初始开发版本，支持膜性能、统计、标准曲线、配液和绘图导出。示例数据为模拟数据。欢迎提交真实问题与改进建议。界面部分术语暂为英文。

License: MIT (see repository LICENSE).
