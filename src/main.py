from constant import MptColumn
from method import MethodType
from operation import (
    CapacityDividedByCathodeWeightMg,
    CurrentDividedByAreaCm2,
    EweShiftOperation,
    FreqNonZeroFilter,
    TimeShiftOperation,
    TimeUnitConverterOperation,
)
from process import ProcessBuilder
from process_flow import ProcessFlowBuilder
from service import MptProcessFlowRunner

# アプリケーション例
if __name__ == "__main__":
    process_cccv = (
        ProcessBuilder()
        .method(MethodType.CCCV)
        .select(
            MptColumn.EWE_V,
            MptColumn.CAPACITY_MA_H,
            MptColumn.I_MA,
            MptColumn.TIME_S,
        )
        .divide_by(MptColumn.NS)
        .apply(
            CurrentDividedByAreaCm2(0.63),
            CapacityDividedByCathodeWeightMg(130e-6),
            EweShiftOperation(1),
            TimeShiftOperation(100),
            TimeUnitConverterOperation("second", "hour"),
        )
        .build()
    )

    process_peis = (
        ProcessBuilder()
        .method(MethodType.PEIS)
        .select(auto=True)
        .divide_by(MptColumn.NS)
        .apply(FreqNonZeroFilter())
        .build()
    )

    process_flow = (
        ProcessFlowBuilder()
        .push(process_cccv)  # 1.mpt
        .push([process_cccv, process_peis])  # 2.mpt
        .push([process_cccv])  # 3.mpt
        .push([process_cccv, process_peis])  # 4.mpt
        .push([process_cccv])  # 5~.mpt
        .is_cyclic(False)
        .build()
    )

    app = MptProcessFlowRunner(process_flow)
    path = r"/path/to/mptDir/"
    results = app.run(path)

    for method_type, result in results.items():
        print("method_type: ", method_type)
        for index, data in result.get_result().items():
            print("file_number: ", index)
            print("filename: ", data.get_file_name())

    cccv = results[MethodType.CCCV]
    cccv_result = cccv.get_result()
    print(cccv_result.keys())
    print(cccv_result[1].get(0))

    peis = results[MethodType.PEIS]
    a = peis.get_result()
    print(a.keys())
    print(a[1].get(0))
