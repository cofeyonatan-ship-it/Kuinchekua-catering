import { useState } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

const menuItems = [
  { id: 1, name: "Aguachile", description: "Fresh shrimp in spicy lime chili sauce.", image: "https://source.unsplash.com/800x600/?aguachile,shrimp,food" },
  { id: 2, name: "Coconut Shrimp", description: "Crispy shrimp coated in coconut flakes.", image: "https://source.unsplash.com/800x600/?coconut,shrimp,food" },
  { id: 3, name: "Shrimp Cocktail", description: "Classic Mexican-style shrimp cocktail.", image: "https://source.unsplash.com/800x600/?shrimp,cocktail,seafood" },
  { id: 4, name: "Ceviche", description: "Fresh seafood cured in citrus juice.", image: "https://source.unsplash.com/800x600/?ceviche,seafood" },
  { id: 5, name: "Mashed Potatoes", description: "Creamy mashed potatoes.", image: "https://source.unsplash.com/800x600/?mashed,potatoes" },
  { id: 6, name: "Alfredo Pasta", description: "Pasta in creamy Alfredo sauce.", image: "https://source.unsplash.com/800x600/?alfredo,pasta" },
  { id: 7, name: "Broccoli Cream Soup", description: "Smooth creamy broccoli soup.", image: "https://source.unsplash.com/800x600/?broccoli,soup" },
  { id: 8, name: "BBQ Ribs", description: "Slow-cooked ribs with BBQ glaze.", image: "https://source.unsplash.com/800x600/?bbq,ribs" },
  { id: 9, name: "Yellow Rice", description: "Seasoned yellow rice.", image: "https://source.unsplash.com/800x600/?yellow,rice" },
  { id: 10, name: "Baked Potatoes", description: "Oven baked potatoes with toppings.", image: "https://source.unsplash.com/800x600/?baked,potato" },
  { id: 11, name: "Mexican Carnitas", description: "Slow cooked pork carnitas.", image: "https://source.unsplash.com/800x600/?carnitas,mexican" },
  { id: 12, name: "Pozole", description: "Traditional Mexican hominy soup.", image: "https://source.unsplash.com/800x600/?pozole,mexican,soup" },
  { id: 13, name: "Chicken Mushroom Cream", description: "Chicken in creamy mushroom sauce.", image: "https://source.unsplash.com/800x600/?chicken,mushroom,cream" },
  { id: 14, name: "Red Tamales", description: "Traditional red chili tamales.", image: "https://source.unsplash.com/800x600/?tamales,red" },
  { id: 15, name: "Green Tamales", description: "Tamales with green sauce.", image: "https://source.unsplash.com/800x600/?tamales,green" },
  { id: 16, name: "Birria", description: "Slow cooked beef birria.", image: "https://source.unsplash.com/800x600/?birria,mexican" },
  { id: 17, name: "Beans", description: "Refried beans traditional style.", image: "https://source.unsplash.com/800x600/?refried,beans" },
  { id: 18, name: "Tacos", description: "Asada, pastor, chicken, lengua.", image: "https://source.unsplash.com/800x600/?tacos,mexican" }
];

const testimonials = [
  { name: "Maria G.", text: "Amazing food and great service for my wedding in Orange County!" },
  { name: "Carlos R.", text: "Everything arrived on time and tasted incredible." },
  { name: "Jessica L.", text: "Professional staff and delicious authentic flavors." }
];

export default function CateringApp() {
  const [selectedItems, setSelectedItems] = useState([]);
  const [guests, setGuests] = useState(50);
  const [serviceType, setServiceType] = useState("drop-off");

  const [name, setName] = useState("");
  const [phone, setPhone] = useState("");
  const [date, setDate] = useState("");
  const [location, setLocation] = useState("");
  const [eventType, setEventType] = useState("");

  const toggleItem = (item) => {
    if (selectedItems.includes(item)) {
      setSelectedItems(selectedItems.filter((i) => i !== item));
    } else {
      setSelectedItems([...selectedItems, item]);
    }
  };

  const buildMessage = () => {
    const items = selectedItems.map((i) => i.name).join(", ");
    return `Hello, I would like a catering quote:\n\nName: ${name}\nPhone: ${phone}\nEvent Type: ${eventType}\nDate: ${date}\nLocation: ${location}\nGuests: ${guests}\nService: ${serviceType}\nMenu: ${items}`;
  };

  const whatsappLink = () => {
    const msg = encodeURIComponent(buildMessage());
    return `https://wa.me/16577121987?text=${msg}`;
  };

  return (
    <div className="min-h-screen bg-white text-gray-900">

      {/* HERO */}
      <div className="text-center py-10 bg-black text-white">
        <h1 className="text-5xl font-bold">K’uinchekua Catering</h1>
        <p className="mt-2 text-lg">Authentic Mexican & Latin Catering in Orange County & surrounding areas</p>
        <p className="mt-2">📞 657-712-1987</p>
        <a href="#menu">
          <Button className="mt-4">View Menu</Button>
        </a>
      </div>

      {/* ABOUT */}
      <div className="max-w-4xl mx-auto p-6 text-center">
        <h2 className="text-3xl font-bold mb-2">About Us</h2>
        <p>
          We provide authentic catering services for weddings, birthdays, corporate events,
          and private parties across Orange County and surrounding counties. Drop-off or full service available.
        </p>
      </div>

      {/* FORM */}
      <div className="max-w-5xl mx-auto p-6 grid md:grid-cols-2 gap-3">
        <Input placeholder="Full Name" value={name} onChange={(e) => setName(e.target.value)} />
        <Input placeholder="Phone" value={phone} onChange={(e) => setPhone(e.target.value)} />
        <Input placeholder="Event Date" value={date} onChange={(e) => setDate(e.target.value)} />
        <Input placeholder="Location" value={location} onChange={(e) => setLocation(e.target.value)} />
        <Input placeholder="Event Type" value={eventType} onChange={(e) => setEventType(e.target.value)} />
        <Input type="number" placeholder="Guests" value={guests} onChange={(e) => setGuests(Number(e.target.value))} />
      </div>

      {/* SERVICE */}
      <div className="text-center mb-8">
        <select className="border p-2" value={serviceType} onChange={(e) => setServiceType(e.target.value)}>
          <option value="drop-off">Drop-Off (Self Serve)</option>
          <option value="full-service">Full Service (2 Hours Staff)</option>
        </select>
      </div>

      {/* MENU */}
      <div id="menu" className="max-w-6xl mx-auto p-6">
        <h2 className="text-3xl font-bold mb-6 text-center">Menu</h2>
        <div className="grid md:grid-cols-3 gap-4">
          {menuItems.map((item) => (
            <Card key={item.id}>
              <CardContent className="p-4">
                <img src={item.image} alt={item.name} className="rounded mb-2 w-full h-48 object-cover" />
                <h3 className="font-bold">{item.name}</h3>
                <p className="text-sm mb-2">{item.description}</p>
                <Button onClick={() => toggleItem(item)}>
                  {selectedItems.includes(item) ? "Remove" : "Add"}
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>

      {/* TESTIMONIALS */}
      <div className="bg-gray-100 p-10 text-center">
        <h2 className="text-3xl font-bold mb-6">What Clients Say</h2>
        <div className="grid md:grid-cols-3 gap-4">
          {testimonials.map((t, i) => (
            <div key={i} className="p-4 bg-white rounded shadow">
              <p>"{t.text}"</p>
              <p className="mt-2 font-bold">- {t.name}</p>
            </div>
          ))}
        </div>
      </div>

      {/* WHATSAPP */}
      <div className="p-6 text-center">
        <a href={whatsappLink()} target="_blank" rel="noreferrer">
          <Button className="text-lg px-6 py-3">Send Quote via WhatsApp</Button>
        </a>
      </div>

      {/* FOOTER */}
      <div className="bg-black text-white text-center p-6">
        <p>K’uinchekua Catering © 2026</p>
        <p>Serving Orange County & surrounding counties</p>
        <p>📞 657-712-1987</p>
      </div>

    </div>
  );
}
