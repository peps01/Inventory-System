from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, SubmitField, SelectField
from wtforms.validators import DataRequired, NumberRange


class InventoryForm(FlaskForm):
    item_code = StringField("Item Code", validators=[DataRequired()])
    item_name = StringField("Item Name", validators=[DataRequired()])
    category = SelectField("Category", validators=[DataRequired()], coerce=str)
    quantity = IntegerField("Quantity", validators=[DataRequired(), NumberRange(min=0)])
    price = FloatField("Price", validators=[DataRequired(), NumberRange(min=0)])
    supplier = SelectField("Supplier", validators=[DataRequired()], coerce=str)
    submit = SubmitField("Save")


class StockForm(FlaskForm):
    quantity = IntegerField("Quantity", validators=[DataRequired(), NumberRange(min=1)])
    notes = StringField("Notes")
    submit = SubmitField("Submit")
