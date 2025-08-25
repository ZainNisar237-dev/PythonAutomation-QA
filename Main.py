from CheckOut import CheckOut
from Navigation import Navigation
from AddProduct import AddProduct
from SignUp import SignUp
from CheckOut import CheckOut

nav=Navigation()
driver= nav.open_site()

select=AddProduct(driver)
select.add_product()

checkout=CheckOut(driver)
checkout.checkout()