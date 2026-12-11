
# address part 1
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return str(self.city) + ', ' + str(self.street) + ', ' + str(self.building_number)


# shipment part 2
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    # Tracking code part 2.1
    def get_tracking_code(self):
        return self.tracking_code

    # Description part 2.2
    def get_description(self):
        return self.description

    # Weight part 2.3
    def get_weight(self):
        return self.weight

    def set_weight(self, value):
        if value <= 0:
            raise ValueError('Weight must be greater than 0')
        self.weight = value

    # Delivery Fee part 2.4
    def get_delivery_fee(self):
        return self.delivery_fee

    def set_delivery_fee(self, value):
        if value <= 0:
            raise ValueError('Delivery fee must be greater than 0')
        self.delivery_fee = value

    # Destination part 2.5
    def get_destination(self):
        return self.destination

    def set_destination(self, value):
        if value.strip() == '':
            raise ValueError('Destination cannot be empty')
        self.destination = value

    # Delivery Address part 2.6
    def get_delivery_address(self):
        return self.delivery_address

    def set_delivery_address(self, value):
        self.delivery_address = value

    # Estimated Cost part 2.7
    def get_estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    # Update Delivery fee part 2.8
    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.set_delivery_fee(new_fee)

    # Print shipment part 2.9
    def print_shipment(self):
        print('Tracking Code :', self.get_tracking_code())
        print('Description   :', self.get_description())
        print('Weight        :', self.get_weight(), 'KG')
        print('Delivery Fee  :', self.get_delivery_fee(), 'EGP')
        print('Destination   :', self.get_destination())
        print('Address       :', self.get_delivery_address().get_full_address())
        print('Estimated Cost:', self.get_estimated_cost(), 'EGP')


# standard shipment part 3.1
class StandardShipment(Shipment):
    def print_shipment(self):
        print('\nStandard Shipment')
        super().print_shipment()


# express shipment part 3.2
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.extra_fee

    def set_extra_fee(self, value):
        if value < 0:
            raise ValueError('Extra fee cannot be negative')
        self.extra_fee = value

    # Override estimated cost part 3.3
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.get_extra_fee()

    def print_shipment(self):
        print("\nExpress Shipment")
        print("Tracking Code :", self.get_tracking_code())
        print("Description   :", self.get_description())
        print("Weight        :", self.get_weight(), "KG")
        print("Delivery Fee  :", self.get_delivery_fee(), "EGP")
        print("Extra Fee     :", self.get_extra_fee(), "EGP")
        print("Destination   :", self.get_destination())
        print("Address       :", self.get_delivery_address().get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")


# International shipment part 4.1
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, value):
        if value.strip() == "":
            raise ValueError("Destination country cannot be empty")
        self.__destination_country = value

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be >= 0")
        self.__customs_fee = value

    # Override estimated cost part 4.2
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.get_customs_fee()

    def print_shipment(self):
        print("\nInternational Shipment")
        print("Tracking Code       :", self.get_tracking_code())
        print("Description         :", self.get_description())
        print("Weight              :", self.get_weight(), "KG")
        print("Delivery Fee        :", self.get_delivery_fee(), "EGP")
        print("Destination         :", self.get_destination())
        print("Address             :", self.get_delivery_address().get_full_address())
        print("Destination Country :", self.get_destination_country())
        print("Customs Fee         :", self.get_customs_fee(), "EGP")
        print("Estimated Cost      :", self.get_estimated_cost(), "EGP")


# Delivery center part 5.1
class DeliveryCenter:
    def __init__(self, center_name):
        self.set_center_name(center_name)
        self.__shipments = [None] * 20

    def get_center_name(self):
        return self.__center_name

    def set_center_name(self, value):
        self.__center_name = value

    # Indexer getter part 5.2
    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    # Indexer setter part 5.3
    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    # Add shipmentpart 5.4
    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    # Search shipmentpart 5.5
    def search_shipment(self, tracking_code):
        for i in range(20):
            if (self.__shipments[i] is not None and
                    self.__shipments[i].get_tracking_code() == tracking_code):
                return self.__shipments[i]
        return None

    # Remove shipment part 5.6
    def remove_shipment(self, tracking_code):
        for i in range(20):
            if (self.__shipments[i] is not None and
                    self.__shipments[i].get_tracking_code() == tracking_code):
                self.__shipments[i] = None
                return True
        return False

    # Print all shipments part 5.7
    def print_all_shipments(self):
        print("\n" + "=" * 40)
        print("Delivery Center :", self.get_center_name())
        print("=" * 40)

        for i in range(20):
            if self.__shipments[i] is not None:
                self.__shipments[i].print_shipment()
                print("-" * 40)


# Main part 6.1
def main():
    center = DeliveryCenter(input("Enter delivery center name: "))

    print("\nStandard shipment:")
    s1 = StandardShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        DeliveryAddress(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        )
    )

    print("\nExpress shipment:")
    s2 = ExpressShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        DeliveryAddress(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        ),
        float(input("Extra fee: "))
    )

    print("\nInternational shipment:")
    s3 = InternationalShipment(
        input("Tracking code: "),
        input("Description: "),
        float(input("Weight: ")),
        float(input("Delivery fee: ")),
        input("Destination: "),
        DeliveryAddress(
            input("City: "),
            input("Street: "),
            int(input("Building number: "))
        ),
        input("Destination country: "),
        float(input("Customs fee: "))
    )

    # Add shipments part 6.2
    for s in (s1, s2, s3):
        if center.add_shipment(s):
            print("\nShipment added successfully.")
        else:
            print("Delivery center is full.")

    # Print all shipments part 6.3
    center.print_all_shipments()

    # Search shipment part 6.4
    search_code = input("\nEnter a tracking code to search: ")
    found = center.search_shipment(search_code)

    if found is not None:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment not found.")

    # Remove shipment part 6.5
    remove_code = input("\nEnter a tracking code to remove: ")

    if center.remove_shipment(remove_code):
        print("Shipment removed.")
    else:
        print("Shipment not found.")

    # Print remaining shipments part 6.6
    center.print_all_shipments()

    # Delivery address copy demonstration part 6.7
    print("\nAddress copy demonstration:")

    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)

    address2.street = "Nasr Street"

    print("Original Address:", address1.get_full_address())
    print("Copied Address  :", address2.get_full_address())


main()
