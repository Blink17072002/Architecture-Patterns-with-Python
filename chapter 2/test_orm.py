from sqlalchemy import select, text
import model


def test_orderline_mapper_can_load_lines(session):
    session.execute(text(
        'INSERT INTO order_lines (orderid, sku, qty) VALUES'
        '("order1", "RED-CHAIR", 12),'
        '("order1", "RED-TABLE", 13),'
        '("order2", "BLUE-LIPSTICK", 14)'
    ))

    session.scalars(select(model.OrderLine)).all()
    expected = [
        model.OrderLine('order1', 'RED-CHAIR', 12),
        model.OrderLine('order1', 'RED-TABLE', 13),
        model.OrderLine('order2', 'BLUE-LIPSTICK', 14),
    ]
    assert session.query(model.OrderLine).all() == expected