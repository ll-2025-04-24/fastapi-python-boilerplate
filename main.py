import requests
from fastapi import FastAPI
from fastapi import HTTPException

app = FastAPI(
    title="Vercel + FastAPI",
    description="Vercel + FastAPI",
    version="1.0.0",
)


def data_statistics(name, date):
    base_url = "https://urge.api.fenqichaoren.com/api/trail/taskList"
    url = f"{base_url}?partner_no=&company_id[]=284&order_no=&mobile=&real_name=&people_type=&brand_id=&pay_level=&mag_user_name={name}&state=4&yq_day=&task_sort=&collection_end={date}+00:00:00,{date}+23:59:59&mob=&pager=1&rows=500&yq_day1=0&yq_day2=0&not_follow_day=0&city_id=&back_fee_phone=&create_time=&assign_time=&finish_time_start=&finish_time_end="
    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "referer": "https://afterloan.console.fenqichaoren.com/",
        "token": "9d3129620e64f85c4a1df15b7069d018",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    }
    list_resp = requests.get(url, headers=headers)
    if list_resp.status_code != 200:
        return False, 0

    resp = list_resp.json()
    data_list = resp['data']['list']
    total = sum([float(d["period_collection_money"]) + float(d["period_collection_damages"]) for d in data_list])
    return True, len(data_list), total


@app.get("/api/query")
async def query(name: str, date: str):
    """查询接口"""
    success, num, total = data_statistics(name, date)

    if not success:
        raise HTTPException(status_code=500, detail="数据查询失败")

    return {
        "status": "success",
        "data": {
            "name": name,
            "num": f"{num}条",
            "date": date,
            "total_amount": total,
            "total_amount_formatted": f"{total:.2f}"
        }
    }


if __name__ == '__main__':
    import uvicorn

    uvicorn.run(app, host='0.0.0.0', port=8000)
